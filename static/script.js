async function loadStudents(){

const res = await fetch("/students")

const students = await res.json()

const list = document.getElementById("list")

list.innerHTML=""

students.forEach(s=>{

list.innerHTML+=`
<li>
${s.name} - ${s.attendance}

<button onclick="mark(${s.id})">Present</button>

<button onclick="removeStudent(${s.id})">Delete</button>

</li>
`

})

}

async function addStudent(){

const name = document.getElementById("name").value

await fetch("/students",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({name})

})

loadStudents()

}

async function removeStudent(id){

await fetch("/students/"+id,{
method:"DELETE"
})

loadStudents()

}

async function mark(id){

await fetch("/attendance/"+id,{
method:"PUT"
})

loadStudents()

}

loadStudents()
