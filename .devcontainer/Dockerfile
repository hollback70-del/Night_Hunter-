FROM archlinux:latest

# പാക്കേജുകൾ അപ്ഡേറ്റ് ചെയ്യുകയും അത്യാവശ്യ ടൂളുകൾ ഇൻസ്റ്റാൾ ചെയ്യുകയും ചെയ്യുന്നു
RUN pacman -Syu --noconfirm && pacman -S --noconfirm \
    sudo \
    openssh \
    python \
    python-pip \
    git \
    curl \
    nano \
    base-devel \
    && ssh-keygen -A

# BlackArch റെപ്പോസിറ്ററി സെറ്റപ്പ് ചെയ്യുന്നു (ഔദ്യോഗിക strap.sh സ്ക്രിപ്റ്റ് വഴി)
RUN curl -s -O https://blackarch.org/strap.sh && \
    chmod +x strap.sh && \
    ./strap.sh && \
    rm -f strap.sh && \
    pacman -Sy --noconfirm

# root യൂസറിന്റെ പാസ്‌വേഡ് 'kannan' ആക്കുന്നു
RUN echo "root:kannan" | chpasswd

# 'kali' എന്ന സാധാരണ യൂസർ ഉണ്ടാക്കി പാസ്‌വേഡ് 'ajay' ആക്കുകയും sudo അനുവദിക്കുകയും ചെയ്യുന്നു
RUN useradd -m -s /bin/bash -G wheel arch && \
    echo "arch:ajay" | chpasswd && \
    echo "arch ALL=(ALL) ALL" > /etc/sudoers.d/arch && \
    chmod 0440 /etc/sudoers.d/arch

# ഡിഫോൾട്ട് വർക്കിംഗ് ഡയറക്ടറിയും യൂസറും 'kali' ആക്കുന്നു
WORKDIR /home/arch
USER arch
