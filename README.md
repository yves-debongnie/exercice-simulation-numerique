# Installing
This project uses the uv package manager for python projects.  For instructions
on how to install UV and tutorials, see here:
[https://docs.astral.sh/uv/getting-started/]




# Quarto website
The results are documented in Quarto notebooks.  To generate the documents, run
the command:
```
uv run quarto render
```
in the root folder.  The website will become available in the site/ subdirectory 
at the project root.  Open site/index.html in a browser to start viewing the
contents.



# Running the tests
```
uv run pytest
```
will run the tests when executed in the root directory of the project.


