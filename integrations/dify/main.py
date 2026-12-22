# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from dify_plugin import DifyPluginEnv, Plugin

plugin = Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=90))

if __name__ == "__main__":
    plugin.run()
