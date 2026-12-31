#define MyAppName "MP3Z"
#define MyAppVersion "1.2.0"
#define MyAppPublisher "MP3Z"
#define MyAppExeName "mp3z.exe"

[Setup]
AppId={{A72F39C1-8B45-4C91-9D25-7F83B19A6240}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

SetupIconFile=assets\favicon.ico
DefaultDirName={autopf}\MP3Z
DefaultGroupName=MP3Z
DisableProgramGroupPage=yes
OutputDir=Output
OutputBaseFilename=MP3Z-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
UninstallDisplayIcon={app}\{#MyAppExeName}
LicenseFile=InfoBeforeFile=licenses\README.md

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na Área de Trabalho"; GroupDescription: "Atalhos adicionais:"; Flags: unchecked

[Files]
Source: "dist\mp3z\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "licenses\*"; DestDir: "{app}\licenses"; Flags: recursesubdirs ignoreversion


[Icons]
Name: "{autoprograms}\MP3Z"; Filename: "{app}\mp3z.exe"; IconFilename: "{app}\mp3z.exe"
Name: "{autodesktop}\MP3Z"; Filename: "{app}\mp3z.exe"; IconFilename: "{app}\mp3z.exe"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Abrir MP3Z"; Flags: postinstall nowait skipifsilent
