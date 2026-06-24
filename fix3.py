content = open('DecentralizedApp/views.py').read()
content = content.replace("api = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001')", "api = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001', check_version=False)")
open('DecentralizedApp/views.py', 'w').write(content)
print('Done!')
