pressureInlet
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    writeFields     false;

    regionType      patch;
    name            inlet;

    operation       areaAverage;
    fields          (p);
}

pressureOutlet
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    writeFields     false;

    regionType      patch;
    name            outlet;

    operation       areaAverage;
    fields          (p);
}
