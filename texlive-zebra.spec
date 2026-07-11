%global tl_name zebra
%global tl_revision 79464

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.1.0
Release:	%{tl_revision}.1
Summary:	Writing revision toolkits
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/zebra
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zebra.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zebra.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/zebra.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides inline note-taking macros (\todo, \comment,
\fixed, \note, \placeholder) for collaborative paper writing. Notes are
colour-coded, numbered, and marked in the margin for quick scanning. A
summary table and clickable note list are appended at the end of the
document. Custom note types and margin symbols are supported. Note: This
package was previously distributed as zebra-goodies. The old name still
works, but prints a deprecation warning. -- "zebra" is the name of the
package author's lab.

