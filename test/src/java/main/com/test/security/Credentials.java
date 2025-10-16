package com.trader.api.security;

import com.trader.core.utils.EnvironmentData;
import com.trader.core.utils.GsonParserUtils;
import com.trader.core.utils.SecretManagerAWSUtils;

import lombok.extern.slf4j.Slf4j;

@Slf4j
public class Credentials {
    public static final DBConfig DB_CONFIG = initCredentials("OraCredKey", DBConfig.class);
    // public static final DBConfig DB_CONFIG1 = initCredentials("OraCredKey1", DBConfig.class);
    public static final TraderKeys ZEUS_KEYS = initCredentials("EncryptionKey", TraderKeys.class);

    private static <TType> TType initCredentials(String keyName, Class<TType> clasType) {
        try {
            String encryption =
                    SecretManagerAWSUtils.getParameter(EnvironmentData.getPropertyValue(keyName));
            return GsonParserUtils.getGson().fromJson(encryption, clasType);
        } catch (Exception e) {
            log.error("Catch in Credentials.initCredentials", e);

            return null;
        }
    }

    // private static <TType> TType initCredentials(String keyName, Class<TType> clasType)  {
    //    try {
    //        String encryption =
    // SecretManagerAWSUtils.getParameter(EnvironmentData.getPropertyValue(keyName));
    //        return GsonParserUtils.getGson().fromJson(encryption, clasType);
    //    }
    //    catch (Exception e) {
    //        e.printStackTrace();
    //        return null;
    //    }
    // }

}
