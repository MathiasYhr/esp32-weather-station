import urequests as requests

url = "https://opendata-download-metfcst.smhi.se/api/category/snow1g/version/1/geotype/point/lon/13.1933/lat/55.7058/data.json"

def find_value(string, target): # Returns the value associated with the target, stops after a comma is found
    index = string.find(target)
    if (index == -1):
        return "Target not found"
    else:
        index_slice = index + len(target)
        sliced = string[index_slice :]

        output = ""
        for char in sliced:
            if char == ',':
                break
            else:
                output += char
        
        return output

def slidingWindowBuffers(response, targets):
    rawRes = response.raw
    package_size = 32
    end = b''
    trail = None
    found_targets = {target : b"empty" for target in targets}

    while True:
        bytes_gotten = rawRes.read(package_size)

        if (bytes_gotten == end):
            print(found_targets)
            rawRes.close()
            return found_targets
        
        if (trail == None):
            trail = bytes_gotten
            continue

        buffer = trail + bytes_gotten
        for target in targets:
            if found_targets[target] == b"empty" and buffer.find(target) != -1:
                buffer = buffer + rawRes.read(16) # Fix later, might become problem is next target is within 16 bytes
                found_targets.update({target : buffer})

                # When found target
                
                if b"empty" not in found_targets.values():
                    rawRes.close()
                    return update_dict(found_targets) 
        
        trail = bytes_gotten

def update_dict(data_dict):

    for key in data_dict:
        data_dict[key] = data_dict[key].decode("utf-8")
    return data_dict

def get_data(targets): # Gets the values for the specific targets put in, returns list containing values
    try:
        request = requests.get(url)
    except OSError as e:
        print(f"Network Error: Details: {e}")
        return "network error"

    if request.status_code != 200:
        print(f"API Error: Details: {request.status_code}")
        request.close()
        return "api error"

    found_bytes = slidingWindowBuffers(request, targets)
    print(found_bytes)

    values = []
    for target_bytecode in targets:
        values.append(find_value(found_bytes[target_bytecode], target_bytecode.decode("utf-8")))
    return values