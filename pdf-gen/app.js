// Variables globales
let currentImage = null;
const { jsPDF } = window.jspdf;

// Elementos del DOM
const nombreInput = document.getElementById('nombre');
const tipoSelect = document.getElementById('tipo');
const dropzone = document.getElementById('dropzone');
const fileInput = document.getElementById('fileInput');
const selectFileBtn = document.getElementById('selectFileBtn');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const removeImageBtn = document.getElementById('removeImageBtn');
const generateBtn = document.getElementById('generateBtn');

// Función para obtener la fecha actual formateada
function getCurrentDate() {
    const now = new Date();
    const day = String(now.getDate()).padStart(2, '0');
    const month = String(now.getMonth() + 1).padStart(2, '0');
    const year = now.getFullYear();
    return `${day}/${month}/${year}`;
}

// Inicializar la aplicación
function init() {
    loadReportTypes();
    setupEventListeners();
}

// Cargar tipos de reportes en el select
function loadReportTypes() {
    reportTypes.forEach(type => {
        const option = document.createElement('option');
        option.value = type.id;
        option.textContent = type.name;
        tipoSelect.appendChild(option);
    });
}

// Configurar event listeners
function setupEventListeners() {
    // Drag and drop
    dropzone.addEventListener('dragover', handleDragOver);
    dropzone.addEventListener('dragleave', handleDragLeave);
    dropzone.addEventListener('drop', handleDrop);

    // Click para seleccionar archivo
    selectFileBtn.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', handleFileSelect);

    // Paste desde clipboard
    document.addEventListener('paste', handlePaste);

    // Eliminar imagen
    removeImageBtn.addEventListener('click', removeImage);

    // Generar PDF
    generateBtn.addEventListener('click', generatePDF);
}

// Manejo de drag and drop
function handleDragOver(e) {
    e.preventDefault();
    dropzone.classList.add('dragover');
}

function handleDragLeave(e) {
    e.preventDefault();
    dropzone.classList.remove('dragover');
}

function handleDrop(e) {
    e.preventDefault();
    dropzone.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0 && files[0].type.startsWith('image/')) {
        loadImage(files[0]);
    }
}

// Manejo de selección de archivo
function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length > 0) {
        loadImage(files[0]);
    }
}

// Manejo de paste desde clipboard
function handlePaste(e) {
    const items = e.clipboardData.items;

    for (let i = 0; i < items.length; i++) {
        if (items[i].type.indexOf('image') !== -1) {
            const blob = items[i].getAsFile();
            loadImage(blob);
            break;
        }
    }
}

// Cargar imagen
function loadImage(file) {
    const reader = new FileReader();

    reader.onload = function (e) {
        currentImage = e.target.result;
        previewImg.src = currentImage;
        dropzone.style.display = 'none';
        imagePreview.style.display = 'block';
    };

    reader.readAsDataURL(file);
}

// Eliminar imagen
function removeImage() {
    currentImage = null;
    previewImg.src = '';
    dropzone.style.display = 'block';
    imagePreview.style.display = 'none';
    fileInput.value = '';
}

// Obtener descripción del tipo seleccionado
function getSelectedTypeDescription() {
    const selectedType = reportTypes.find(type => type.id === tipoSelect.value);
    return selectedType ? selectedType : null;
}

// Generar PDF
function generatePDF() {
    const nombre = nombreInput.value.trim();
    const tipo = tipoSelect.value;

    if (!nombre) {
        alert('Por favor, ingrese un nombre para el reporte.');
        return;
    }

    if (!tipo) {
        alert('Por favor, seleccione un tipo de reporte.');
        return;
    }

    const typeInfo = getSelectedTypeDescription();
    const fileName = `${nombre}-${typeInfo.id}.pdf`;

    // Crear el PDF
    const doc = new jsPDF();

    // Configuración
    const margin = 20;
    const pageWidth = doc.internal.pageSize.getWidth();
    const pageHeight = doc.internal.pageSize.getHeight();
    const maxWidth = pageWidth - (margin * 2);

    let yPosition = margin;

    // Título
    doc.setFontSize(20);
    doc.setFont(undefined, 'bold');
    doc.text(nombre, margin, yPosition);
    yPosition += 10;

    // Tipo de reporte
    doc.setFontSize(14);
    doc.setTextColor(100, 100, 100);
    doc.text(typeInfo.name, margin, yPosition);
    yPosition += 8;

    // Fecha actual
    doc.setFontSize(10);
    doc.setTextColor(150, 150, 150);
    doc.text(`Fecha: ${getCurrentDate()}`, margin, yPosition);
    yPosition += 10;

    // Línea separadora
    doc.setDrawColor(200, 200, 200);
    doc.line(margin, yPosition, pageWidth - margin, yPosition);
    yPosition += 10;

    // Descripción
    doc.setFontSize(12);
    doc.setTextColor(0, 0, 0);
    doc.setFont(undefined, 'normal');

    const splitDescription = doc.splitTextToSize(typeInfo.description, maxWidth);
    doc.text(splitDescription, margin, yPosition);
    yPosition += (splitDescription.length * 7) + 10;

    // Agregar imagen si existe
    if (currentImage) {
        // Verificar si hay espacio suficiente, si no, agregar nueva página
        const imgHeight = 100;
        if (yPosition + imgHeight > pageHeight - margin) {
            doc.addPage();
            yPosition = margin;
        }

        const img = new Image();
        img.src = currentImage;

        // Calcular dimensiones manteniendo aspect ratio
        const imgWidth = maxWidth;
        const ratio = img.height / img.width;
        const finalHeight = imgWidth * ratio;
        const finalImgHeight = Math.min(finalHeight, 150);
        const finalImgWidth = finalImgHeight / ratio;

        doc.addImage(
            currentImage,
            'JPEG',
            margin + (maxWidth - finalImgWidth) / 2,
            yPosition,
            finalImgWidth,
            finalImgHeight
        );
    }

    // Guardar el PDF
    doc.save(fileName);
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', init);