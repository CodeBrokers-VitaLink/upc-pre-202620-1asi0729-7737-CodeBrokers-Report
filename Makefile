.PHONY: pdf clean

pdf:
	@echo Generando PDF con Pandoc...
ifeq ($(OS),Windows_NT)
	@if not exist build mkdir build
else
	@mkdir -p build
endif
	pandoc --sandbox --defaults=config/defaults.yaml
	@echo ¡PDF generado exitosamente en la carpeta build/!

clean:
	@echo Limpiando directorio de construccion...
ifeq ($(OS),Windows_NT)
	@if exist build rmdir /S /Q build
else
	@rm -rf build
endif
