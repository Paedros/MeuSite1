function salvar(){

let texto = document.getElementById("texto").value

fetch("/save",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({texto:texto})
})
.then(r=>r.json())
.then(()=>{
carregar()
})

}

function carregar(){

fetch("/cartas")
.then(r=>r.json())
.then(data=>{

let area = document.getElementById("cartas")
area.innerHTML=""

if(data.length <=10){

data.forEach(c=>{

let div = document.createElement("div")
div.className="carta"
div.innerHTML = c.data + "<br>" + c.texto

area.appendChild(div)

})

}else{

let envelopes = Math.ceil(data.length/10)

for(let i=0;i<envelopes;i++){

let div = document.createElement("div")
div.className="carta"
div.innerHTML="📩 Envelope "+(i+1)

area.appendChild(div)

}

}

})

}

carregar()

// desenho

let canvas = document.getElementById("desenho")
let ctx = canvas.getContext("2d")

let desenhando=false

canvas.onmousedown = ()=>desenhando=true
canvas.onmouseup = ()=>desenhando=false

canvas.onmousemove = (e)=>{

if(!desenhando) return

ctx.fillRect(e.offsetX,e.offsetY,3,3)

}