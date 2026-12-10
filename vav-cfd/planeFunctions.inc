
station_0p5D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_0p5D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (0.9 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_0p5D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_0p5D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (0.9 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


station_1D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_1D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.0 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_1D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_1D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.0 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


station_2D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_2D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.2 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_2D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_2D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.2 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


station_3D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_3D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.4 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_3D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_3D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.4 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


station_4D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_4D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.6 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_4D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_4D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.6 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


station_5D_areaAverage
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_5D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.8 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       areaAverage;
    fields          (Ux);
}


station_5D_CoV
{
    type            surfaceFieldValue;
    libs            (fieldFunctionObjects);

    log             true;
    writeFields     false;

    regionType      sampledSurface;
    name            plane_5D;

    sampledSurfaceDict
    {
        type            cuttingPlane;
        planeType       pointAndNormal;

        pointAndNormalDict
        {
            basePoint       (1.8 0 0);
            normalVector    (1 0 0);
        }

        interpolate     true;
    }

    operation       CoV;
    fields          (Ux);
}


centerlineProbes
{
    type            probes;
    libs            (sampling);

    fields          (U);

    probeLocations
    (
        (0.9 0 0)
        (1.0 0 0)
        (1.2 0 0)
        (1.4 0 0)
        (1.6 0 0)
        (1.8 0 0)
    );
}
