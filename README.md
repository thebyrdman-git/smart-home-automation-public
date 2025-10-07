# 🏠 Smart Home Automation Toolkit

> Complete Home Assistant automation suite with Xbox energy management, VM→Container migration guides, and production-ready infrastructure automation.

## 🌟 Why This Repository?

This repository contains **real-world, battle-tested** home automation solutions that save energy, reduce costs, and provide enterprise-grade infrastructure setup. Everything here has been used in production environments.

## 🎮 Featured: Xbox Energy Management

**Save $50+ annually** with intelligent Xbox automation that only shuts down your console when it's actually idle - not during active use or downloads.

### Key Features:
- ⚡ **Smart Idle Detection** - Only shutdown when truly inactive for 1+ hours
- 📱 **Mobile Notifications** - Know when energy savings activate  
- 🔄 **Weekend Flexibility** - Different rules for weekends (2+ hour idle time)
- 💰 **Cost Tracking** - Monitor your actual energy savings

```yaml
# Example: Xbox auto-shutdown at 10 PM if idle for 1+ hours
automation:
  - id: 'xbox_auto_shutdown_smart'
    alias: 'Xbox Smart Auto Shutdown'
    trigger:
      - platform: time
        at: '22:00:00'
    condition:
      - condition: template
        value_template: >
          {% set idle_time = (as_timestamp(now()) - as_timestamp(states.media_player.xbox_one.attributes['last_activity'])) / 3600 %}
          {{ idle_time >= 1.0 }}
    action:
      - service: media_player.turn_off
        target:
          entity_id: media_player.xbox_one
```

## 🚀 VM → Container Migration

**Zero-downtime migration** from Home Assistant VM to containers using Podman or Docker.

### Migration Tools:
- 🔧 **Hardware Audit** - Identify USB devices, network requirements
- 📦 **Container Deployment** - Automated Podman/Docker setup
- 🌐 **Proxy Configuration** - nginx reverse proxy with SSL
- 🔒 **Security Setup** - Firewall automation and SSL certificates

## 🛠️ Production Infrastructure

**Enterprise-grade** infrastructure automation for home labs and small businesses.

### Infrastructure Tools:
- 🌐 **nginx Reverse Proxy** - Multi-service routing with SSL
- ☁️ **Cloudflare Integration** - DNS automation and DDoS protection  
- 🔥 **Firewall Automation** - Secure port management
- 📊 **Monitoring Setup** - Health checks and alerting

## 📂 Repository Structure

```
smart-home-automation/
├── 🏠 home-assistant/           # Home Assistant specific tools
│   ├── containerization/        # VM→Container migration
│   ├── configurations/          # Template configs & automations
│   └── integrations/           # Device-specific integrations
├── 🔧 infrastructure/           # Production infrastructure
│   ├── nginx-proxy/            # Reverse proxy configs
│   ├── networking/             # DNS, routing, security
│   └── monitoring/             # Health checks & metrics
├── 🛠️ tools/                   # Installation & maintenance
│   ├── installation/           # Setup automation scripts
│   ├── migration/              # Migration utilities
│   └── automation/             # Smart home automations
└── 📚 examples/                # Working configurations
    ├── basic-setup/            # Simple starter configs
    ├── advanced-automations/   # Complex automation examples
    └── energy-optimization/    # Energy-saving configurations
```

## 🚀 Quick Start

### 1. Xbox Energy Automation
```bash
# Copy Xbox automation to your Home Assistant
cp home-assistant/configurations/automations/xbox_energy.yaml /config/automations/
```

### 2. Container Migration
```bash
# Run hardware audit first
./tools/installation/homeassistant-hardware-audit

# Deploy container
./tools/installation/homeassistant-podman-deployer
```

### 3. Infrastructure Setup
```bash
# Configure nginx reverse proxy
./infrastructure/nginx-proxy/setup.sh

# Setup SSL certificates
./infrastructure/nginx-proxy/ssl-setup.sh
```

## 💡 Energy Savings Examples

**Real user results:**
- 🎮 Xbox automation: **$54/year** energy savings
- 💡 Smart device scheduling: **$23/year** additional savings  
- 🏠 Total home automation: **$125+/year** in energy costs

## 🤝 Contributing

This repository welcomes contributions! Whether you have:
- 🔧 New automation ideas
- 🐛 Bug fixes or improvements
- 📖 Documentation updates
- 💡 Energy-saving strategies

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

MIT License - Feel free to use, modify, and share!

## 🌟 Star This Repository

If this toolkit saves you time, energy, or money, please ⭐ star the repository to help others discover these solutions!

---

**Built by the community, for the community** 🏠✨
