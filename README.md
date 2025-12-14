# Science utils

Ensemble de programme permettant de traiter des données et les afficher avec pour objectif de fonctionner dans un cadre commun.

## Commands

### Plot

Sorte de gnuplot basé sur matplotlib.

Examples:

- plot a single curve fitting a quadratic curve

```bash
plot simple --from csv --fit "f(x)=x^2+x+1" data
```

- plot several curves, each one with a quadratic fit

```bash
plot multi --from csv --fit "f(x)=x^2+x+1" data
```

Options:

- --from \[_json_, _csv_, _data_ (default), _regex_\]: data format of the input
- --filter -f: filter to apply to input **after or before parsing ?**
- --fit _fn_: function to fit
- --print -p: Print generated code. Data used for this code is saved in another file (data.txt)
- --save _filename_: Save fig into _filename_
- --graph -g: options related to graph
  - title
  - axis, xaxis, yaxis
  - lims, xlim, ylim
  - legend: Display as much legend as curves

### Aggregate

Get data from various sources: URLs, files, databases, ...

Examples:

```bash
agg [OPTIONS]... [URL]...
```

Options:

- --output -O _file_ (default: -):  The documents will not be written to the appropriate files, but all will be concatenated together and written to file.  If - is used as file, documents will be printed to standard output.

### Filter

Filter data

Examples:

- Filter data originated from URLs or files as csv and print to standard output.

```bash
filter --from csv [URL|file]...
```

Options:

- --from \[_json_, _csv_, _data_ (default), _regex_ \]: data format of the input
- --to \[_json_, _csv_, _data_ (default) \]: data format of the output
- --output -O _file_ (default: -):  The documents will not be written to the appropriate files, but all will be concatenated together and written to file.  If - is used as file, documents will be printed to standard output.

## Reflexions personnelles

La commande plot comprend toutes les étapes du processus. On peut recuperer, convertir (depuis un format), filtrer, afficher code généré et plotter. Pour pouvoir print le code, utilisation [builder pattern](https://www.youtube.com/watch?v=2f1FkGQTarc).

[Réutilisation code](https://www.youtube.com/watch?v=N_ypJwV8Q8I)
[CLI](https://www.youtube.com/watch?v=g7EGMWvJ1fI)
