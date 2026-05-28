let pdfCount = 0;
let quizCount = 0;
let questionCount = 0;


/* Upload PDF */

async function uploadPDF(){

let file =
document.getElementById(
"pdfFile"
).files[0];

if(!file){

addBot(
"📂 Please choose a PDF first."
);

return;

}

showTyping();

let formData =
new FormData();

formData.append(
"file",
file
);

try{

let response =
await fetch(

"/upload",

{

method:"POST",

body:formData

}

);

removeTyping();

let data =
await response.json();

pdfCount++;

document.getElementById(
"pdfCount"
).innerText = pdfCount;

addBot(

"✅ PDF uploaded successfully.\nYou can now ask questions."

);

}
catch{

removeTyping();

addBot(
"Upload failed."
);

}

}


/* Ask Questions */

async function sendQuestion(){

let question =
document.getElementById(
"question"
).value.trim();

if(question==="")
return;

questionCount++;

document.getElementById(
"questionCount"
).innerText =
questionCount;

addUser(
question
);

document.getElementById(
"question"
).value="";

showTyping();

try{

let response =
await fetch(

"/ask",

{

method:"POST",

headers:{

"Content-Type":
"application/json"

},

body:JSON.stringify({

question:question

})

}

);

let data =
await response.json();

removeTyping();

addBot(
data.response
);

}
catch{

removeTyping();

addBot(
"Unable to process request."
);

}

}


/* Summary */

async function generateSummary(){

showTyping();

try{

let response =
await fetch(
"/summary"
);

let data =
await response.json();

removeTyping();

addBot(

"📄 <b>SUMMARY</b><br><br>" +

data.summary.replace(/\n/g,"<br>")

);

}
catch{

removeTyping();

addBot(
"Summary generation failed."
);

}

}


/* Quiz */

async function generateQuiz(){

showTyping();

try{

let response =
await fetch(
"/quiz"
);

let data =
await response.json();

quizCount++;

document.getElementById(
"quizCount"
).innerText =
quizCount;

removeTyping();

addBot(

"📝 <b>QUIZ GENERATED</b><br><br>" +

data.quiz.replace(/\n/g,"<br>")

);

}
catch{

removeTyping();

addBot(
"Quiz generation failed."
);

}

}


/* USER MESSAGE */

function addUser(msg){

let chat =
document.getElementById(
"chatBox"
);

chat.innerHTML +=

`

<div class="user">

${msg}

</div>

`;

scrollChat();

}


/* BOT MESSAGE */

function addBot(msg){

let chat =
document.getElementById(
"chatBox"
);

chat.innerHTML +=

`

<div class="bot-row">

<div class="avatar">

🤖

</div>

<div class="bot">

${msg}

</div>

</div>

`;

scrollChat();

}


/* Typing */

function showTyping(){

let chat =
document.getElementById(
"chatBox"
);

chat.innerHTML +=

`

<div
class="bot-row"
id="typing">

<div class="avatar">

🤖

</div>

<div class="bot">

Typing...

</div>

</div>

`;

scrollChat();

}

function removeTyping(){

let typing =

document.getElementById(
"typing"
);

if(typing){

typing.remove();

}

}


/* History */

async function showHistory(){

showTyping();

let response =
await fetch(
"/history"
);

let data =
await response.json();

removeTyping();

addBot(
"📜 <b>Recent Chat History</b>"
);

for(let item of data){

addBot(

"<b>Q:</b> " +

item.question +

"<br><br><b>A:</b> " +

item.answer

);

}

}


/* New Chat */

function newChat(){

document.getElementById(
"chatBox"
).innerHTML = "";

addBot(

"👋 New chat started.<br>Upload notes and ask anything."

);

}


/* Time */

function updateTime(){

const now =
new Date();

document.getElementById(
"timeText"
).innerText =

now.toLocaleTimeString(
[],
{
hour:'2-digit',
minute:'2-digit'
}
);

document.getElementById(
"dateText"
).innerText =

now.toDateString();

}

updateTime();

setInterval(
updateTime,
1000
);


/* Enter Key */

document.getElementById(
"question"
).addEventListener(

"keypress",

function(e){

if(e.key==="Enter"){

sendQuestion();

}

}

);


/* Scroll */

function scrollChat(){

let chat =
document.getElementById(
"chatBox"
);

chat.scrollTop =
chat.scrollHeight;

}

function openSettings(){

document.getElementById(
"settingsPanel"
).style.display="flex";

}

function closeSettings(){

document.getElementById(
"settingsPanel"
).style.display="none";

}

function toggleDarkMode(){

document.body.classList.toggle(
"dark-mode"
);

}