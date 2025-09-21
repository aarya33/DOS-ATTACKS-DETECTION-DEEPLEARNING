import os
import numpy as np
import tensorflow as tf
from django.utils.timezone import now
from django.conf import settings
from .models import iprequest, blocked

import datetime
class HoneypotSystem:
    def __init__(self):
        self.model = self._load_dos_model()
        print(f"Model loaded: {self.model is not None}")

    def _load_dos_model(self):
        """Load your trained CNN model"""
        try:
            model_path = os.path.join(settings.BASE_DIR, 'static', 'model1.json')
            weights_path = os.path.join(settings.BASE_DIR, 'static', 'model1.h5')
            
            if not os.path.exists(model_path):
                print(f"Model file missing at {model_path}")
                return None
                
            if not os.path.exists(weights_path):
                print(f"Weights file missing at {weights_path}")
                return None
                
            with open(model_path, 'r') as json_file:
                model = tf.keras.models.model_from_json(json_file.read())
                model.load_weights(weights_path)
                model.compile(optimizer='adam', 
                            loss='binary_crossentropy',
                            metrics=['accuracy'])
                return model
        except Exception as e:
            print(f"Failed to load model: {str(e)}")
            return None

    def analyze_request(self, request):
        """Main analysis pipeline"""
        ip = self._get_real_ip(request)
        
        # Block known malicious IPs immediately
        if self._is_blocked(ip):
            self._log_attack(request, ip, "Blocklist hit")
            return "blocked", {"reason": "IP in blocklist"}

        # Log all requests
        self._log_request(request, ip)
        
        # Check for attacks
        attack_type, features = self._detect_attacks(ip)
        if attack_type:
            self._log_attack(request, ip, attack_type, features)
            self._block_ip(ip, attack_type)
            return "blocked", {"type": attack_type, "features": features}
            
        return "allowed", None

    def _detect_attacks(self, ip):
        """Run both model and threshold checks"""
        recent_requests = iprequest.objects.filter(ipaddress=ip).order_by('-timestamp')[:8]
        
        if len(recent_requests) < 8:
            return None, None
            
        # Convert timestamps to features
        time_deltas = self._extract_features(recent_requests)
        
        # 1. Deep Learning Detection
        if self.model:
            try:
                prediction = self.model.predict(np.array(time_deltas).reshape(1, 8, 1))
                if prediction[0][0] > 0.7:  # Assuming >70% confidence means attack
                    return "CNN-Detected DoS", time_deltas
            except Exception as e:
                print(f"Model prediction failed: {e}")
        
        # 2. Rate-Limit Fallback
        if iprequest.objects.filter(ipaddress=ip).count() > 15:
            return "Rate-Limit DoS", time_deltas
            
        return None, None

    def _extract_features(self, requests):
        """Convert request timestamps to time deltas"""
        return [
            (now() - r.timestamp).total_seconds() 
            for r in requests
            if isinstance(r.timestamp, datetime.datetime)
        ]

    def _log_request(self, request, ip):
        """Store all requests for analysis"""
        meta = {
            'method': request.method,
            'headers': {k: str(v) for k, v in request.headers.items()},
            'params': dict(request.GET)
        }
        
        iprequest.objects.create(
            ipaddress=ip,
            user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
            request_path=request.get_full_path()[:200],
            request_meta=meta
        )

    def _log_attack(self, request, ip, attack_type, features=None):
        """Detailed attack logging to terminal"""
        print(f"\n🚨 ATTACK DETECTED 🚨")
        print(f"IP: {ip}")
        print(f"Type: {attack_type}")
        print(f"Path: {request.get_full_path()}")
        print(f"Features: {features}")
        print(f"User Agent: {request.META.get('HTTP_USER_AGENT')}\n")

    def _block_ip(self, ip, reason):
        """Add IP to blocklist"""
        blocked.objects.get_or_create(
            ipaddress=ip,
            defaults={'reason': reason}
        )
        iprequest.objects.filter(ipaddress=ip).update(is_malicious=True)

    def _is_blocked(self, ip):
        return blocked.objects.filter(ipaddress=ip).exists()

    def _get_real_ip(self, request):
        """Get client IP even behind proxies"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        return x_forwarded_for.split(',')[0] if x_forwarded_for else request.META.get('REMOTE_ADDR')

# Initialize the system
honeypot_system = HoneypotSystem()

def analyze_request(request):
    """Wrapper function for easy imports"""
    return honeypot_system.analyze_request(request)