# ANTA

## Running Tests

Tests needs to be defined on the 
```
anta nrfu --username admin --inventory ./inventory.yml --password " " --catalog ./catalog.yml
```

## Executing commands

To collect tech-support logs:

```
anta exec collect-tech-support  --username admin --inventory ./inventory.yml --password " "
```

To collect snapshots:

```
anta exec snapshot --username admin --inventory ./inventory.yml --password " " --commands-list ./commands.yml --output ./
```

To debug a command focusing on a device:

```
anta debug run-cmd --command "show interfaces et25/1" --username admin --inventory ./inventory.yml --password " " --device smv123
```

Ref: https://anta.arista.com/stable/

## Debug

```
anta -l DEBUG --log-file anta.log exec collect-tech-support  --username admin --inventory ./inventory.yml --password " "
```