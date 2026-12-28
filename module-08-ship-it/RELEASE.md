# Release checklist

## Before
- [ ] The spec says what changed, and every test passes
- [ ] A copy of today's data is saved somewhere else, and I have opened that copy
- [ ] The password is set on the host. It is not in the code

## Release
- [ ] The new version passes its health check before it goes live
- [ ] The address starts with `https://`. Without it, the password can be read on the way

## After
- [ ] `/health` shows the new version
- [ ] A real page opens, and asks for the password first
- [ ] I have rolled back once, on purpose, and come forward again
