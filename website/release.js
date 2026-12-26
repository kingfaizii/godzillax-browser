const releaseURL = "https://github.com/kingfaizii/godzillax-browser/releases/download/alpha-1/GodzillaX-Windows.zip";
if(releaseURL.startsWith("https://github.com/") && releaseURL.includes("/releases/")){
 const link=document.querySelector("#win");
 link.href=releaseURL;
 link.removeAttribute("aria-disabled");
 link.removeAttribute("style");
 link.querySelector("span").innerHTML="Download Windows<i>Windows 11 x64 · GitHub Releases</i>";
}
