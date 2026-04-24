import urequests as requests

def find_value(string, target): # Returns the value associated with the target, stops after a comma is found
    index = string.find(target)
    if (index == -1):
        return "Target not found"
    else:
        index_slice = index + len(target)
        sliced = string[index_slice :]
        #print(sliced)

        output = ""
        for char in sliced:
            if char == ',':
                break
            else:
                output += char
        
        return output

'''
OLD VERSION OF SLIDINGWINDOWBUFFER

def slidingWindowBuffer(response, target): # Finds the first occurence of the target, returns unfiltered string contains 80 bytes maximum
    rawRes = response.raw
    package_size = 32
    end = b''
    trail = None

    while True:
        bytes_gotten = rawRes.read(package_size)

        if (bytes_gotten == end):
            print("Not found")
            rawRes.close()
            break 
        
        if (trail == None):
            trail = bytes_gotten
            continue

        buffer = trail + bytes_gotten
        if buffer.find(target) > 0:
            buffer = buffer + rawRes.read(16)
            rawRes.close()
            return buffer.decode("utf-8")
        
        else:
            trail = bytes_gotten
'''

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