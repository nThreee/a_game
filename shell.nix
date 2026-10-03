
{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  packages = [
    pkgs.raylib
    (pkgs.python3.withPackages (python-pkgs: with python-pkgs; [
      # numpy
      # select Python packages here
      raylib-python-cffi
    ]))
  ];
}

