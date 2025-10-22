def binary_sum(A:list, B:list) -> list:
    sum = int(A,2) + int(B,2)
    print(sum)
    
    if ( (sum/2**16)>=1 ):
        sum+=1
    
    result = bin(sum%2**16)

    return result[2:]


def calc_checksum(data: list) -> list:
    result = data[0:15]
    for i in range(15,len(data),16):
        result = binary_sum(result,data[i:i+16])
    
    return result

def generate_segment(message: list)