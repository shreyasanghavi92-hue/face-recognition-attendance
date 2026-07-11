import {useRef, useState} from "react";


function CameraCapture({onCapture}){


const videoRef = useRef(null);

const canvasRef = useRef(null);

const [stream,setStream] = useState(null);



const startCamera = async()=>{


const mediaStream = await navigator.mediaDevices.getUserMedia({

video:true

});


videoRef.current.srcObject = mediaStream;


setStream(mediaStream);


}




const captureImage = ()=>{


const video = videoRef.current;

const canvas = canvasRef.current;


canvas.width = video.videoWidth;

canvas.height = video.videoHeight;



const ctx = canvas.getContext("2d");


ctx.drawImage(

video,

0,

0,

canvas.width,

canvas.height

);



canvas.toBlob((blob)=>{


const file = new File(

[blob],

"camera_face.jpg",

{

type:"image/jpeg"

}

);


onCapture(file);



},

"image/jpeg"

);



}




const stopCamera = ()=>{


if(stream){


stream.getTracks().forEach(

track=>track.stop()

);


}


}



return(


<div>


<h4>
Camera
</h4>



<video

ref={videoRef}

autoPlay

width="400"

/>



<br/>


<button

className="btn btn-success mt-2"

onClick={startCamera}

>

Open Camera

</button>




<button

className="btn btn-primary mt-2 ms-2"

onClick={captureImage}

>

Capture

</button>




<button

className="btn btn-danger mt-2 ms-2"

onClick={stopCamera}

>

Stop

</button>



<canvas

ref={canvasRef}

style={{

display:"none"

}}

/>



</div>


)


}


export default CameraCapture;