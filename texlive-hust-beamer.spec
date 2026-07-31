%global tl_name hust-beamer
%global tl_revision 79729

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.7.1
Release:	%{tl_revision}.1
Summary:	An unofficial 16:9 Beamer theme for Huazhong University of Science and Techno...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/themes/hust-beamer
License:	cc-by-sa-4 lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/hust-beamer.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/hust-beamer.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package provides an unofficial 16:9 Beamer theme for Huazhong
University of Science and Technology. It provides coordinated cover,
section, outline, content, and closing pages, a compact title system,
itemized lists, semantic blue and pink boxes, and bundled vector HUST
identity assets. The package targets XeLaTeX and LuaLaTeX and builds on
beamer and Moloch.

