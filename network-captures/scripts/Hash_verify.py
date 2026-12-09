import os
import hashlib

pcap_folder = "PCAP_FILES"
pcap_file = os.path.join(pcap_folder, "network_traffic.pcapng")

if not os.path.isfile(pcap_file):
    raise FileNotFoundError("check the pcap file name and folder")

def calc_sha256(file_path: str):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as capture_file:
        for block in iter(lambda: capture_file.read(4096), b""):
            sha256.update(block)
    return sha256.hexdigest()

original_hash = calc_sha256(pcap_file)
print("PCAP file", pcap_file)
print("File_Size", os.path.getsize(pcap_file))
print("sha256: ", original_hash)