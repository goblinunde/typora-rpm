Buildroot: /home/yyt/Downloads/deb/typora-1.9.3
Name: typora
Version: 1.9.3
Release: 2
Summary: A minimal Markdown reading & writing app.
License: Commercial (see /usr/share/doc/typora/copyright)
Distribution: Debian (Converted)
Group: Converted/editors

%define _rpmdir ../
%define _rpmfilename %%{NAME}-%%{VERSION}-%%{RELEASE}.%%{ARCH}.rpm
%define _unpackaged_files_terminate_build 0

%description
Markdown Editor converted from a deb package by alien.

%files
# 1. 执行文件
"/usr/bin/typora"

# 2. 桌面入口文件
"/usr/share/applications/typora.desktop"

# 3. 文档目录 (仅声明 typora 子目录)
%dir "/usr/share/doc/typora/"
"/usr/share/doc/typora/copyright"

# 4. 图标文件 (直接指向具体文件，不声明公共目录)
"/usr/share/icons/hicolor/128x128/apps/typora.png"
"/usr/share/icons/hicolor/256x256/apps/typora.png"
"/usr/share/icons/hicolor/32x32/apps/typora.png"
"/usr/share/icons/hicolor/64x64/apps/typora.png"

# 5. Lintian 覆盖文件
%dir "/usr/share/lintian/"
%dir "/usr/share/lintian/overrides/"
"/usr/share/lintian/overrides/typora"

# 6. Typora 核心程序目录 (递归包含所有内容)
"/usr/share/typora/"
