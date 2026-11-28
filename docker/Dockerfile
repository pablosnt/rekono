ARG LABEL_CREATED
ARG LABEL_VERSION
ARG LABEL_REVISION
ARG LABEL_URL="https://github.com/pablosnt/rekono"
ARG LABEL_SOURCE="https://github.com/pablosnt/rekono"
ARG LABEL_DOCUMENTATION="https://github.com/pablosnt/rekono/wiki"
ARG LABEL_AUTHORS="Pablo Santiago López"
ARG LABEL_LICENSES="GPL-3.0"

ARG BACKEND_DEBIAN_DEPENDENCIES="libpq-dev libmagic1 libgcc-s1 libxml2-dev libxslt-dev python3-dev libjpeg-dev zlib1g-dev"


FROM node:26-trixie-slim AS build-email-templates

ENV CI=true

COPY email-templates /templates
WORKDIR /templates

# Build HTML templates compatible with Django
RUN PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1]") && \
    npm install -g pnpm@${PNPM_VERSION} && \
    pnpm install --frozen-lockfile --prod --ignore-scripts && \
    pnpm email export --outDir /templates/dist && \
    node scripts/unescape-django-tags.mjs /templates/dist


FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim AS build-backend

ARG BACKEND_DEBIAN_DEPENDENCIES

COPY backend/ /code
COPY frontend/public /code/static
COPY --from=build-email-templates /templates/dist/ /code/platforms/email/templates/
COPY config.yaml /rekono/
WORKDIR /code

RUN mkdir -p /opt/python/ /dpkg && \
    # Explicitly install python in order to export it to the next stage
    uv python install --managed-python --install-dir /tmp/python && \
    # Save python environment
    mv $(find /tmp/python -maxdepth 1 -type d -name 'cpython-*')/* /opt/python/ && \
    # Remove pip as uv doesn't need it
    uv pip uninstall --python /opt/python/bin/python --break-system-packages pip && \
    rm -rf /opt/python/lib/python*/ensurepip && \
    # Install debian dependencies required to build python dependencies
    apt update && \
    apt install --yes --no-install-recommends $BACKEND_DEBIAN_DEPENDENCIES && \
    # Install python dependencies
    uv sync --no-dev --locked --project /code --python /opt/python/bin/python && \
    # Download debian dependencies to export them to the next stage
    rm -rf /var/cache/apt/archives /var/lib/apt/lists && \
    apt update && \
    apt install --yes --no-install-recommends apt-rdepends && \
    apt install --reinstall --download-only --yes --no-install-recommends $BACKEND_DEBIAN_DEPENDENCIES && \
    apt-rdepends --state-show=Installed --state-follow=Installed $BACKEND_DEBIAN_DEPENDENCIES | grep -vE '^( |PreDepends:|Depends:)' | sort -u | awk '{print $1}' | xargs -r apt install --reinstall --download-only --yes --no-install-recommends && \
    for package in /var/cache/apt/archives/*.deb; do dpkg-deb -x $package /dpkg; done


FROM gcr.io/distroless/base-debian13:nonroot AS backend

ARG LABEL_CREATED
ARG LABEL_AUTHORS
ARG LABEL_URL
ARG LABEL_SOURCE
ARG LABEL_DOCUMENTATION
ARG LABEL_VERSION
ARG LABEL_REVISION
ARG LABEL_LICENSES
LABEL org.opencontainers.image.created=$LABEL_CREATED
LABEL org.opencontainers.image.authors=$LABEL_AUTHORS
LABEL org.opencontainers.image.url=$LABEL_URL
LABEL org.opencontainers.image.source=$LABEL_SOURCE
LABEL org.opencontainers.image.documentation=$LABEL_DOCUMENTATION
LABEL org.opencontainers.image.version=$LABEL_VERSION
LABEL org.opencontainers.image.revision=$LABEL_REVISION
LABEL org.opencontainers.image.licenses=$LABEL_LICENSES
LABEL org.opencontainers.image.title="Rekono Backend"
LABEL org.opencontainers.image.description="Rekono backend image based on a distroless debian image"

ENV PATH=/opt/python/bin:$PATH
ENV REKONO_HOME=/rekono

# sh required to define RKN_SECRET_KEY dynamically
COPY --from=busybox:musl /bin/sh /usr/bin/sh
COPY --chmod=755 --chown=65532:65532 docker/entrypoints/deploy-backend.sh /entrypoints/deploy-backend.sh
COPY --from=build-backend --chown=65532:65532 /rekono /rekono
COPY --from=build-backend --chown=65532:65532 /code /code
COPY --from=build-backend /dpkg /
COPY --from=build-backend /opt/python /opt/python
COPY --from=build-backend /usr/local/bin/uv /bin/

WORKDIR /code


FROM node:26-trixie-slim AS build-frontend

ENV CI=true

COPY frontend /code
WORKDIR /code

# Build frontend for production
RUN PNPM_VERSION=$(node -p "require('./package.json').packageManager.split('@')[1]") && \
    npm install -g pnpm@${PNPM_VERSION} && \
    pnpm install --frozen-lockfile --prod --ignore-scripts && \
    pnpm run build


FROM gcr.io/distroless/nodejs26-debian13:nonroot AS frontend

ARG LABEL_CREATED
ARG LABEL_AUTHORS
ARG LABEL_URL
ARG LABEL_SOURCE
ARG LABEL_DOCUMENTATION
ARG LABEL_VERSION
ARG LABEL_REVISION
ARG LABEL_LICENSES
LABEL org.opencontainers.image.created=$LABEL_CREATED
LABEL org.opencontainers.image.authors=$LABEL_AUTHORS
LABEL org.opencontainers.image.url=$LABEL_URL
LABEL org.opencontainers.image.source=$LABEL_SOURCE
LABEL org.opencontainers.image.documentation=$LABEL_DOCUMENTATION
LABEL org.opencontainers.image.version=$LABEL_VERSION
LABEL org.opencontainers.image.revision=$LABEL_REVISION
LABEL org.opencontainers.image.licenses=$LABEL_LICENSES
LABEL org.opencontainers.image.title="Rekono Frontend"
LABEL org.opencontainers.image.description="Rekono frontend image based on a distroless debian image"

COPY --from=build-frontend --chown=65532:65532 /code/.output/ /app
# wget required to healthcheck
COPY --from=busybox:musl /bin/wget /usr/bin/wget

WORKDIR /app
EXPOSE 3000
# nosemgrep: dockerfile.security.missing-user.missing-user
CMD ["server/index.mjs"]


FROM kalilinux/kali-last-release:latest AS worker

ARG BACKEND_DEBIAN_DEPENDENCIES

ARG LABEL_CREATED
ARG LABEL_AUTHORS
ARG LABEL_URL
ARG LABEL_SOURCE
ARG LABEL_DOCUMENTATION
ARG LABEL_VERSION
ARG LABEL_REVISION
ARG LABEL_LICENSES
LABEL org.opencontainers.image.created=$LABEL_CREATED
LABEL org.opencontainers.image.authors=$LABEL_AUTHORS
LABEL org.opencontainers.image.url=$LABEL_URL
LABEL org.opencontainers.image.source=$LABEL_SOURCE
LABEL org.opencontainers.image.documentation=$LABEL_DOCUMENTATION
LABEL org.opencontainers.image.version=$LABEL_VERSION
LABEL org.opencontainers.image.revision=$LABEL_REVISION
LABEL org.opencontainers.image.licenses=$LABEL_LICENSES
LABEL org.opencontainers.image.title="Rekono Worker"
LABEL org.opencontainers.image.description="Rekono worker image based on Kali Linux that includes all the hacking tools supported by Rekono"

ENV PATH=/opt/python/bin:$PATH
ENV REKONO_HOME=/rekono

COPY --from=build-backend /opt/python /opt/python
COPY --from=build-backend /usr/local/bin/uv /bin/
COPY --from=build-backend /code /code
WORKDIR /code

# Install hacking tools supported via apt
RUN apt update && \
    # Don't generate the snakeoil certificate of the ssl-cert package (required by metasploit-framework),
    # since it's not used and it crashes when the arm64 image is built on amd64 using QEMU
    dpkg-divert --local --rename --divert /usr/sbin/make-ssl-cert.real /usr/sbin/make-ssl-cert && \
    ln -s /bin/true /usr/sbin/make-ssl-cert && \
    TOOLS="nmap theharvester nikto sslscan sslyze cmseek zaproxy exploitdb metasploit-framework joomscan gitleaks smbmap nuclei gobuster seclists dirb" && \
    apt install --yes --no-install-recommends $TOOLS $BACKEND_DEBIAN_DEPENDENCIES libcap2-bin git ca-certificates sudo binutils file && \
    # Finish any pending package configuration so dpkg is left in a clean state
    dpkg --configure -a && \
    # Grant capabilities required to nmap in order to get it running in a rootless environment
    setcap cap_net_raw,cap_net_admin,cap_net_bind_service+eip $(which nmap) && \
    # Clean apt resources
    apt autoremove -y && \
    apt clean -y && \
    apt autoclean -y && \
    rm -rf /var/lib/apt/lists /var/cache/apt/ && \
    # Install hacking tools via pip
    uv pip install --system --break-system-packages --exclude-newer "2 days" ssh-audit dirsearch && \
    # Remove the sources of the Dirsearch Rust engine, since it's not built nor used
    rm -rf /opt/python/lib/python3*/site-packages/dirsearch/native && \
    # Install hacking tools from source
    mkdir -p /opt && \
    git clone https://github.com/fullhunt/log4j-scan.git /opt/log4j-scan && \
    git clone https://github.com/fullhunt/spring4shell-scan.git /opt/spring4shell-scan && \
    git clone https://github.com/maldevel/EmailHarvester.git /opt/EmailHarvester && \
    git clone https://github.com/internetwache/GitTools.git /opt/GitTools && \
    uv pip install --system --break-system-packages --python /opt/python/bin/python -r /opt/log4j-scan/requirements.txt && \
    uv pip install --system --break-system-packages --python /opt/python/bin/python -r /opt/spring4shell-scan/requirements.txt && \
    uv pip install --system --break-system-packages --python /opt/python/bin/python -r /opt/EmailHarvester/requirements.txt && \
    # Clean uv cache, which keeps a copy of every installed package
    uv cache clean && \
    # Update tooling resources. The parentheses keep "|| true" from also ignoring the
    # failures of all the previous commands, which would hide a broken image
    (searchsploit --update || true) && \
    # The exploits database is updated as root via Git, so the rootless user can't have write access
    # to it. Otherwise, it could tamper with the Git repository to get commands executed as root
    chmod -R go-w /usr/share/exploitdb && \
    # Rootless user
    useradd --uid 65532 --create-home rekono && \
    chown -R rekono:rekono /opt && \
    chown -R rekono:rekono /code && \
    echo "rekono ALL=(root) NOPASSWD: /usr/local/sbin/update-tooling.sh" > /etc/sudoers.d/rekono-update-tooling && \
    chmod 440 /etc/sudoers.d/rekono-update-tooling && \
    chown -R rekono:rekono /usr/share/cmseek && \
    chown -R rekono:rekono /usr/share/seclists && \
    chown -R rekono:rekono /usr/share/dirb/wordlists

COPY --from=build-backend --chown=rekono:rekono /rekono /rekono
COPY --chmod=755 --chown=rekono:rekono docker/entrypoints/initializer.sh /entrypoints/initializer.sh
COPY --chmod=755 --chown=rekono:rekono docker/entrypoints/executions-worker.sh /entrypoints/executions-worker.sh
COPY --chmod=700 --chown=root:root docker/entrypoints/update-tooling.sh /usr/local/sbin/update-tooling.sh
USER rekono

# Pre-install nuclei templates in the rekono user's home
RUN nuclei -update-templates
