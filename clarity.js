/* Microsoft Clarity. The project ID lives only in this file.
   Replace CLARITY_PROJECT_ID with the ID from clarity.microsoft.com
   (Settings → Overview, the value in the install snippet).
   While the placeholder is still here, this file does not load the Clarity tag. */
var CLARITY_PROJECT_ID = "CLARITY_PROJECT_ID";
(function(c,l,a,r,i,t,y){
  if (!i || i === "CLARITY_PROJECT_ID") return;
  c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
  t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
  y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
})(window, document, "clarity", "script", CLARITY_PROJECT_ID);
