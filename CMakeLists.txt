set(Namespace_SRCS
        freecad/sheet_stamping/init_gui.py
        freecad/sheet_stamping/__init__.py
        freecad/sheet_stamping/my_numpy_function.py
        freecad/sheet_stamping/version.py
        freecad/sheet_stamping/resources/C:/Users/Misha/Downloads/freecad%20(1).svg
        freecad/sheet_stamping/resources/translations/sheet_stamping_es-ES.qm
        freecad/sheet_stamping/resources/translations/sheet_stamping_es-ES.ts
)

SOURCE_GROUP("" FILES ${Namespace_SRCS})

ADD_CUSTOM_TARGET(SEARCHBAR ALL
        SOURCES ${Namespace_SRCS}
)

fc_copy_sources(SEARCHBAR "${CMAKE_BINARY_DIR}/Mod/sheet_stamping" ${Namespace_SRCS})

INSTALL(
    FILES
        ${Namespace_SRCS}
    DESTINATION
        Mod/SearchBar
)
