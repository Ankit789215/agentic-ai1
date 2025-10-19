// Three.js 3D Background Animation for APK Detection Dashboard
// Warm, elegant floating particles with smooth animations

class ThreeJSBackground {
    constructor() {
        this.container = document.getElementById('threejs-container');
        this.scene = null;
        this.camera = null;
        this.renderer = null;
        this.particles = null;
        this.animationId = null;
        
        // Warm color palette
        this.colors = {
            primary: 0xff6b35,    // Warm Orange
            secondary: 0xf7931e,  // Golden Orange
            accent: 0xff8c42,     // Soft Orange
            light: 0xfff5e6,      // Light Peach
            cream: 0xfef7f0       // Warm Cream
        };
        
        this.init();
    }
    
    init() {
        if (!this.container) return;
        
        this.createScene();
        this.createCamera();
        this.createRenderer();
        this.createParticles();
        this.createLights();
        this.animate();
        this.handleResize();
    }
    
    createScene() {
        this.scene = new THREE.Scene();
        this.scene.fog = new THREE.Fog(0xfef7f0, 50, 200);
    }
    
    createCamera() {
        this.camera = new THREE.PerspectiveCamera(
            75,
            window.innerWidth / window.innerHeight,
            0.1,
            1000
        );
        this.camera.position.z = 50;
    }
    
    createRenderer() {
        this.renderer = new THREE.WebGLRenderer({
            alpha: true,
            antialias: true
        });
        this.renderer.setSize(window.innerWidth, window.innerHeight);
        this.renderer.setPixelRatio(window.devicePixelRatio);
        this.renderer.setClearColor(0x000000, 0);
        this.container.appendChild(this.renderer.domElement);
    }
    
    createParticles() {
        const particleCount = 200;
        const geometry = new THREE.BufferGeometry();
        const positions = new Float32Array(particleCount * 3);
        const colors = new Float32Array(particleCount * 3);
        const sizes = new Float32Array(particleCount);
        
        // Create particle positions and properties
        for (let i = 0; i < particleCount; i++) {
            const i3 = i * 3;
            
            // Random positions in a sphere
            const radius = Math.random() * 100 + 20;
            const theta = Math.random() * Math.PI * 2;
            const phi = Math.acos(Math.random() * 2 - 1);
            
            positions[i3] = radius * Math.sin(phi) * Math.cos(theta);
            positions[i3 + 1] = radius * Math.sin(phi) * Math.sin(theta);
            positions[i3 + 2] = radius * Math.cos(phi);
            
            // Random warm colors
            const colorChoice = Math.random();
            let color;
            if (colorChoice < 0.4) {
                color = new THREE.Color(this.colors.primary);
            } else if (colorChoice < 0.7) {
                color = new THREE.Color(this.colors.secondary);
            } else if (colorChoice < 0.9) {
                color = new THREE.Color(this.colors.accent);
            } else {
                color = new THREE.Color(this.colors.light);
            }
            
            colors[i3] = color.r;
            colors[i3 + 1] = color.g;
            colors[i3 + 2] = color.b;
            
            // Random sizes
            sizes[i] = Math.random() * 3 + 1;
        }
        
        geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
        geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));
        geometry.setAttribute('size', new THREE.BufferAttribute(sizes, 1));
        
        // Create particle material
        const material = new THREE.ShaderMaterial({
            uniforms: {
                time: { value: 0 },
                pixelRatio: { value: window.devicePixelRatio }
            },
            vertexShader: `
                attribute float size;
                attribute vec3 color;
                uniform float time;
                uniform float pixelRatio;
                varying vec3 vColor;
                
                void main() {
                    vColor = color;
                    
                    vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
                    
                    // Add gentle floating animation
                    mvPosition.y += sin(time * 0.5 + position.x * 0.01) * 2.0;
                    mvPosition.x += cos(time * 0.3 + position.z * 0.01) * 1.5;
                    
                    gl_PointSize = size * pixelRatio * (300.0 / -mvPosition.z);
                    gl_Position = projectionMatrix * mvPosition;
                }
            `,
            fragmentShader: `
                varying vec3 vColor;
                
                void main() {
                    // Create soft circular particles
                    float distanceToCenter = distance(gl_PointCoord, vec2(0.5));
                    float alpha = 1.0 - smoothstep(0.0, 0.5, distanceToCenter);
                    
                    gl_FragColor = vec4(vColor, alpha * 0.6);
                }
            `,
            transparent: true,
            blending: THREE.AdditiveBlending,
            depthWrite: false
        });
        
        this.particles = new THREE.Points(geometry, material);
        this.scene.add(this.particles);
    }
    
    createLights() {
        // Ambient light for overall illumination
        const ambientLight = new THREE.AmbientLight(0xfef7f0, 0.3);
        this.scene.add(ambientLight);
        
        // Point light for warmth
        const pointLight = new THREE.PointLight(0xff6b35, 0.5, 100);
        pointLight.position.set(20, 20, 20);
        this.scene.add(pointLight);
        
        // Directional light for depth
        const directionalLight = new THREE.DirectionalLight(0xf7931e, 0.3);
        directionalLight.position.set(-20, -20, -20);
        this.scene.add(directionalLight);
    }
    
    animate() {
        this.animationId = requestAnimationFrame(() => this.animate());
        
        const time = Date.now() * 0.001;
        
        // Update particle material time uniform
        if (this.particles && this.particles.material.uniforms) {
            this.particles.material.uniforms.time.value = time;
        }
        
        // Rotate particles slowly
        if (this.particles) {
            this.particles.rotation.y = time * 0.1;
            this.particles.rotation.x = time * 0.05;
        }
        
        // Gentle camera movement
        if (this.camera) {
            this.camera.position.x = Math.sin(time * 0.1) * 5;
            this.camera.position.y = Math.cos(time * 0.15) * 3;
            this.camera.lookAt(this.scene.position);
        }
        
        this.renderer.render(this.scene, this.camera);
    }
    
    handleResize() {
        window.addEventListener('resize', () => {
            if (!this.camera || !this.renderer) return;
            
            this.camera.aspect = window.innerWidth / window.innerHeight;
            this.camera.updateProjectionMatrix();
            this.renderer.setSize(window.innerWidth, window.innerHeight);
        });
    }
    
    destroy() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        
        if (this.renderer && this.container) {
            this.container.removeChild(this.renderer.domElement);
        }
        
        // Clean up Three.js objects
        if (this.scene) {
            this.scene.clear();
        }
        
        if (this.renderer) {
            this.renderer.dispose();
        }
    }
}

// Initialize Three.js background when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    // Check if Three.js is available
    if (typeof THREE !== 'undefined') {
        window.threeJSBackground = new ThreeJSBackground();
    } else {
        console.warn('Three.js not loaded. 3D background animation disabled.');
    }
});

// Clean up on page unload
window.addEventListener('beforeunload', () => {
    if (window.threeJSBackground) {
        window.threeJSBackground.destroy();
    }
});

// Performance optimization: pause animation when tab is not visible
document.addEventListener('visibilitychange', () => {
    if (window.threeJSBackground) {
        if (document.hidden) {
            // Pause animation
            if (window.threeJSBackground.animationId) {
                cancelAnimationFrame(window.threeJSBackground.animationId);
                window.threeJSBackground.animationId = null;
            }
        } else {
            // Resume animation
            if (!window.threeJSBackground.animationId) {
                window.threeJSBackground.animate();
            }
        }
    }
});






