package com.test.security;

import java.io.Serializable;

@Data
public class DBConfig2 implements Serializable, KKCK, KKCK2 {
    private static final long serialVersionUID = 1L;
    private String url;
    private String user;
    private String pass;
}
