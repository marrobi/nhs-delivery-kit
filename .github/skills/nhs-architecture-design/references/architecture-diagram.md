# Architecture Diagram — Icons, Layout, Export and Check

The `nhs-architecture-design` skill reads this file in Step 7.

## Use the official Azure icons

Show each Azure resource with its official Azure architecture icon. Do not draw Azure resources as plain boxes. The draw.io Azure library (`img/lib/azure2/`) contains the [Microsoft Azure architecture icons](https://learn.microsoft.com/azure/architecture/icons/). Use an image shape with this style:

```text
image;aspect=fixed;html=1;points=[];align=center;verticalLabelPosition=bottom;verticalAlign=top;fontSize=12;image=img/lib/azure2/<category>/<Icon_Name>.svg;
```

| Resource | Icon path |
|---|---|
| App Service | `img/lib/azure2/app_services/App_Services.svg` |
| App Service plan | `img/lib/azure2/app_services/App_Service_Plans.svg` |
| Key Vault | `img/lib/azure2/security/Key_Vaults.svg` |
| Application Insights | `img/lib/azure2/management_governance/Application_Insights.svg` |
| Log Analytics workspace | `img/lib/azure2/management_governance/Log_Analytics_Workspaces.svg` |
| Virtual network | `img/lib/azure2/networking/Virtual_Networks.svg` |
| Subnet | `img/lib/azure2/networking/Subnet.svg` |
| Private endpoint | `img/lib/azure2/networking/Private_Endpoint.svg` |
| Managed identity | `img/lib/azure2/identity/Managed_Identities.svg` |
| Azure Database for PostgreSQL | `img/lib/azure2/databases/Azure_Database_PostgreSQL_Server.svg` |
| Azure SQL | `img/lib/azure2/databases/Azure_SQL.svg` |
| Azure Cosmos DB | `img/lib/azure2/databases/Azure_Cosmos_DB.svg` |

For other resources, search the draw.io Azure library for the icon. Do not guess a path. If you cannot find the icon, stop and tell the user.

## Layout and style

- Draw the flow from left to right: users, then the frontend, the backend, the data stores and the external systems.
- Draw the VNet as a container. Put the subnets and the private endpoints inside it.
- Use NHS blue (`#005eb8`) for NHS-specific components and external NHS systems. Use the Azure icons for Azure resources.
- Put a label on each arrow. Show the direction of the data flow.
- Do not let shapes, labels or arrows overlap. Keep the labels short.

## Example draw.io XML structure

```xml
<mxfile>
  <diagram name="Architecture">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- Add nodes and edges here -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

## Export the diagrams to PNG

Export every diagram to PNG, so that the high-level design, ADRs, slide decks and the documentation site can show it:

```bash
scripts/export-diagrams.sh docs/architecture
```

The script writes a `.png` file next to each `.drawio` and `.mmd` file. Use draw.io for architecture and deployment diagrams. Use Mermaid (`.mmd`) for sequence, data-flow and entity-relationship diagrams. Embed the PNG in the high-level design, for example `![Architecture](architecture.png)`. Keep the source file and the PNG together.

If the script fails because the draw.io CLI, `xvfb-run` or mermaid-cli is missing, stop and tell the user. These tools are installed by `.devcontainer/install-diagram-tools.sh`. Do not skip the export.

## Check the PNG

Open each exported PNG and look at it. Check that:

- each Azure resource shows its Azure icon, not a blank or a broken image
- no shapes, labels or arrows overlap, and no label is cut off
- the diagram matches the Components table

Fix each problem, export again and check again. Do not tell the user that the diagram is ready until the PNG passes this check.
