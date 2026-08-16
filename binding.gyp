{
  'targets': [
    {
      'target_name': 'oniguruma',
      'type': 'static_library',
      'conditions': [
        ['OS=="win"', {
          'msvs_disabled_warnings': [
            4244,  # conversion from '__int64' to 'int', possible loss of data
          ],
          'defines': [
            'ONIG_EXTERN=extern',
          ],
        }],
        ['OS=="linux"', {
          'cflags': [
            '-w',
          ],
        }],
      ],
      'direct_dependent_settings': {
        'include_dirs': [
          'deps/onig-configured',
          'deps/onig/src',
        ],
      },
      'include_dirs': [
        'deps/onig-configured',
        'deps/onig/src',
      ],
      'sources': [
        'deps/onig/src/ascii.c',
        'deps/onig/src/big5.c',
        'deps/onig/src/cp1251.c',
        'deps/onig/src/euc_jp.c',
        'deps/onig/src/euc_jp_prop.c',
        'deps/onig/src/euc_kr.c',
        'deps/onig/src/euc_tw.c',
        'deps/onig/src/gb18030.c',
        'deps/onig/src/iso8859_10.c',
        'deps/onig/src/iso8859_11.c',
        'deps/onig/src/iso8859_13.c',
        'deps/onig/src/iso8859_14.c',
        'deps/onig/src/iso8859_15.c',
        'deps/onig/src/iso8859_16.c',
        'deps/onig/src/iso8859_1.c',
        'deps/onig/src/iso8859_2.c',
        'deps/onig/src/iso8859_3.c',
        'deps/onig/src/iso8859_4.c',
        'deps/onig/src/iso8859_5.c',
        'deps/onig/src/iso8859_6.c',
        'deps/onig/src/iso8859_7.c',
        'deps/onig/src/iso8859_8.c',
        'deps/onig/src/iso8859_9.c',
        'deps/onig/src/koi8.c',
        'deps/onig/src/koi8_r.c',
        'deps/onig/src/mktable.c',
        'deps/onig/src/onig_init.c',
        'deps/onig/src/regcomp.c',
        'deps/onig/src/regenc.c',
        'deps/onig/src/regerror.c',
        'deps/onig/src/regexec.c',
        'deps/onig/src/regext.c',
        'deps/onig/src/reggnu.c',
        'deps/onig/src/regparse.c',
        'deps/onig/src/regposerr.c',
        'deps/onig/src/regposix.c',
        'deps/onig/src/regsyntax.c',
        'deps/onig/src/regtrav.c',
        'deps/onig/src/regversion.c',
        'deps/onig/src/sjis.c',
        'deps/onig/src/sjis_prop.c',
        'deps/onig/src/st.c',
        'deps/onig/src/unicode.c',
        'deps/onig/src/utf16_be.c',
        'deps/onig/src/utf16_le.c',
        'deps/onig/src/utf32_be.c',
        'deps/onig/src/utf32_le.c',
        'deps/onig/src/utf8.c',
      ],
    },
    {
      'target_name': 'onig_scanner',
      'dependencies': [
        'oniguruma'
      ],
      'include_dirs': [ '<!(node -e "require(\'nan\')")' ],
      'sources': [
        'src/onig-result.cc',
        'src/onig-reg-exp.cc',
        'src/onig-scanner.cc',
        'src/onig-scanner-worker.cc',
        'src/onig-searcher.cc',
        'src/onig-string.cc'
      ],
      'conditions': [
        ['OS=="mac"', {
          'xcode_settings': {
            'OTHER_CPLUSPLUSFLAGS': ['-std=c++17', '-stdlib=libc++'],
            'MACOSX_DEPLOYMENT_TARGET': '10.7.0',
          }
        }],
        ['OS in "linux solaris"', {
          'cflags': [
            '-std=c++17',
            '-Wno-unused-result',
            '-Wno-missing-field-initializers',
          ],
          'cflags_cc!': [
            '-fno-rtti'
          ]
        }],
        ['OS=="win"', {
          'msvs_disabled_warnings': [
            4244,  # conversion from 'double' to 'int', possible loss of data
            4267,  # conversion from 'size_t' to 'int', possible loss of data
            4530,  # C++ exception handler used, but unwind semantics are not enabled
          ],
          'msvs_settings': {
            'VCCLCompilerTool' : {
              'AdditionalOptions' : ['/EHsc']
            }
          },
          'defines': [
            'ONIG_EXTERN=extern',
          ],

        }],
        ['OS=="freebsd"', {
          'cflags': [
            '-std=c++17',
          ]
        }]
      ]
    }
  ]
}
