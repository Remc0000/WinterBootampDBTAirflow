# WinterBootampDBTAirflow

**From an empty Fabric workspace to a tested sales data pipeline, with GitHub
Copilot as your engineering partner.** You will create a Lakehouse, load a small
sales dataset, build and test your transformations with native Lakehouse dbt,
and validate the results. You create the resources yourself:
only a Fabric capacity and workspace are provided. Building a semantic model
is an optional extension. **Airflow is deferred**, not required for this session:
do not create or start an Airflow environment for the core lab.

**Before you build:** inspect the Fabric skills available in Copilot. Do they
cover native **dbt**, the **Lakehouse adapter**, and **Airflow**? If a capability
is missing, should you create your own skill or use **Microsoft Learn MCP**?
Explain your choice before executing anything. The two reviewed dbt skills are
included in [skills/](skills/README.md); see the
[guidance below](#skills-or-microsoft-learn-mcp) for this challenge.

## Participant lab steps

**Starting point:** you have an existing Fabric capacity and workspace.
You perform the setup below; the instructor does not pre-create your items.
Use a dedicated participant workspace. You need workspace administrator access
or an administrator's help to configure the small Spark pool and its default.
The native dbt execute REST API requires Member or higher. The core lab does
not require workspace identity or an Airflow connection.

| Step | Participant action |
|---|---|
| 1 | Create a **schema-enabled** Lakehouse named `sales_lakehouse`. Before starting Spark, configure the lab's small compute: a workspace admin creates a custom Spark pool named `SalesLabSmall`, **Memory optimized / Small**, autoscale **1–2 nodes**, dynamic executors **1–1**. Two nodes allow one 4-vCore driver plus one 4-vCore executor; a maximum of one node is too small. Select this pool for the notebook. In a **dedicated participant workspace**, make it the workspace default for the native dbt execution too; record the previous default and restore it afterwards. Do not change a shared workspace default without its owner's approval. See [custom Spark pools](https://learn.microsoft.com/fabric/data-engineering/create-custom-spark-pools). |
| 2 | Download [notebooks/load_sales_lakehouse.ipynb](https://raw.githubusercontent.com/Remc0000/WinterBootampDBTAirflow/main/notebooks/load_sales_lakehouse.ipynb), import it as a Fabric notebook, attach `sales_lakehouse` as the **default Lakehouse**, and run all cells once. Its first executable cell limits Spark to one driver and one executor (4 vCores / 28 GB each). It creates and loads `seed.customers`, `seed.products` and `seed.orders`. This is **the Microsoft GitHub lab's small sales dataset, not Fabric's built-in sample data**. The ready-to-run **Spark SQL** definitions and actual records are also available in [sql/01_create_seed_tables.sql](sql/01_create_seed_tables.sql) and [sql/02_load_seed_data.sql](sql/02_load_seed_data.sql). These write Delta tables through Spark, not through the read-only Lakehouse SQL analytics endpoint. |
| 3 | Confirm the notebook's full-row checks: **5 customers, 5 products, 10 orders**, and total revenue **6423.00**. Existing conflicting/duplicate data makes the notebook stop before inserting sample rows; reruns use insert-only MERGEs rather than duplicate inserts or overwrites. Stop the notebook session after the load finishes, before starting dbt, to avoid overlapping Spark sessions. |
| 4 | Create a native dbt Job named `sales_dbt_job`. In **dbt configurations → change adapter**, select **Fabric Lakehouse**, select `sales_lakehouse`, and set **Schema = `dbo`**. Apply the profile. The Lakehouse adapter is **`dbt-fabricspark` 1.12.2** in Fabric-managed dbt runtime **1.0** (dbt Core **1.11**, Python **3.12**), per the [current Microsoft runtime matrix](https://learn.microsoft.com/fabric/data-factory/dbt-job-overview#supported-adapters-and-runtime). Do not install or upgrade a local adapter for this native job. |
| 5 | Download [fabric-dbt-hol-project.zip](fabric-dbt-hol-project.zip?raw=true) and import it into the native Job. This repository's ZIP is **adapted for Lakehouse**: source catalog from `target.lakehouse`, Spark-compatible models, and Delta table materializations for staging and marts. `dbt_project.yml` is at ZIP root; the editable project is also at this repository's root. Inspect its three sources, six models and six tests with Copilot. Set **Advanced Settings → Threads = 1**, **Fail fast = On**, **Full refresh = Off**; leave native scheduling disabled. |
| 6 | Execute a full native dbt **Build** and inspect actual model/test results, compiled SQL and lineage. Wait for completion; a submitted run is not proof of success. |
| 7 | Run [sql/03_verify_marts.sql](sql/03_verify_marts.sql) in a Spark SQL notebook attached to `sales_lakehouse`. This starter uses the saved target schema **`dbo`**: `dbo.stg_orders`, `dbo.dim_customer`, `dbo.dim_product` and `dbo.fct_sales`. The `staging`/`marts` folders organize models, not physical schemas. Trace order **1002** from source to fact: quantity **1**, unit price **1200.00**, sales amount **1200.00**. Expected overall sales are **6423.00** across **10 orders**. Stop your verification session when finished. |
| 8 — Optional | Create a Direct Lake semantic model containing `dim_customer`, `dim_product` and `fct_sales`. Add the two one-to-many dimension-to-fact relationships and a `Total Sales` measure; explore sales by product and customer. |

**Deferred follow-up:** orchestrate and schedule the existing native dbt Job
with Fabric Airflow. No Airflow setup, DAG upload or scheduled run is required
now, and no ready-to-upload, runtime-verified DAG is claimed. Native dbt
scheduling also stays disabled. The optional semantic model and the deferred
Airflow extension are outside the core lab's time target.

## Downloads and uploads

All required project/data downloads are hosted in this repository.
On GitHub, use the download link below rather than saving the HTML preview.
If the notebook opens as JSON in your browser, use **Save as** and keep the
filename **`load_sales_lakehouse.ipynb`** (not `.txt` or `.html`). Alternatively,
open its [GitHub file page](https://github.com/Remc0000/WinterBootampDBTAirflow/blob/main/notebooks/load_sales_lakehouse.ipynb)
and select **Download raw file**.

| File or folder | Where it goes |
|---|---|
| [load_sales_lakehouse.ipynb](https://raw.githubusercontent.com/Remc0000/WinterBootampDBTAirflow/main/notebooks/load_sales_lakehouse.ipynb) | Import into your Fabric workspace as a **Notebook**; attach `sales_lakehouse` before running. |
| [fabric-dbt-hol-project.zip](fabric-dbt-hol-project.zip?raw=true) | Import into the **native dbt Job**, not the Lakehouse file browser. Keep the ZIP intact; its nine project files have `dbt_project.yml` at ZIP root. |
| [01_create_seed_tables.sql](sql/01_create_seed_tables.sql?raw=true) and [02_load_seed_data.sql](sql/02_load_seed_data.sql?raw=true) | Already embedded in the load notebook. Inspect these editable Spark SQL sources; do not run a second load just because separate SQL files are supplied. |
| [03_verify_marts.sql](sql/03_verify_marts.sql?raw=true) | Paste the SQL into a notebook cell starting with `%%sql`, attached to `sales_lakehouse`. This is Spark SQL, not a script to upload to the read-only SQL analytics endpoint. |
| [skills/](skills/README.md) | Review/register both **complete skill directories** in your Copilot client. Do not upload these to Fabric or import them into the dbt ZIP. |

## Skills or Microsoft Learn MCP?

Inspect the skills' descriptions and instructions rather than assuming a
skill exists or that its name proves it supports this workflow.
This repository includes reviewed copies of
[dbt-authoring-cli](skills/dbt-authoring-cli/SKILL.md) and
[dbt-consumption-cli](skills/dbt-consumption-cli/SKILL.md), their companion
references and license. These files are **not automatically installed or
loaded**. Follow [skills/README.md](skills/README.md) for Copilot CLI registration.

The [API-versus-browser audit](skills/dbt-authoring-cli/references/api-first-lakehouse.md)
distinguishes observed behavior from API possibilities.
The [Microsoft Learn coverage reference](skills/dbt-authoring-cli/references/microsoft-learn-reference.md)
maps 14 reviewed pages to instructions, including the complete definition
contract, adapter/authentication matrix, Azure DevOps, pipeline activity,
Variable Library CI/CD, OneLake logs and pricing.
The [refresh policy](skills/dbt-authoring-cli/references/refresh-and-validation.md)
requires periodic source checks and updates when relevant new information is
found; it does not silently install updates or start compute.

- **Current product guidance:** use Microsoft Learn MCP to search/fetch official
  documentation. You do not need to author a skill just to research the lab.
  If Learn MCP is unavailable, use Microsoft Learn in your browser.
- **Reusable team instructions:** optionally create a small repository-local
  skill after researching and reviewing the workflow. Include prerequisites,
  safety checks and evidence requirements; skill authoring is not a prerequisite.

A skill supplies guidance; Microsoft Learn MCP supplies documentation.
Neither grants permissions nor automatically provides a Fabric execution tool.
Check your client's tools, or perform the documented portal actions yourself.
Do not install local dbt or external Airflow as a shortcut.

Ask Copilot:

```text
Inspect the Fabric skills and MCP tools available in this client.
Which explicitly support native Fabric dbt Jobs, the Fabric Lakehouse
adapter and Apache Airflow Jobs? Distinguish guidance from execution tools.
For gaps, use Microsoft Learn MCP, if available, to research current official
documentation. Should we reuse a skill, write a reusable skill, or just use
Learn MCP for this exercise? Explain the trade-off before taking action.
Do not create resources, install packages or change tenant settings yet.
Airflow is deferred: do not start or configure an Airflow environment.
```

## Time and compute

The SQL, notebook and ZIP are **Lakehouse adaptations**, not Warehouse scripts
that participants must convert. Staging and marts are physical Delta tables;
the Lakehouse SQL analytics endpoint remains read-only for table data.
Spark runtime versions and the managed **dbt** runtime are separate version
numbers. A small Spark pool does not select or upgrade the dbt adapter.

The Lakehouse load and native Build were executed on a trial capacity:
**six successful models, six passing tests**, 5 customers, 5 products and
10 fact rows. Actual source-to-fact values matched, including order 1002;
source and fact revenue were both **6423.00**. OneLake run artifacts and
committed Delta files were read back without starting another Spark session.
The successful load took **3m55s**; the native dbt job took **8m55s**
including startup (dbt's own execution timer: **5m47s**). Failed setup attempts
are not included in those successful-run durations.

The actual log confirmed **dbt Core 1.11.8 / fabricspark 1.12.2**. A non-fatal
adapter `UnexpectedJinjaBlockDeprecation` warning was recorded. The adapter's
environment-aware schema macro did not honor `+schema: gold/staging` as
`dbo_gold/dbo_staging` in this native target; the starter therefore omits those
ineffective settings and the verification SQL uses the observed `dbo` schema.

The target for the **core Lakehouse/dbt lab is 50 minutes**, excluding the optional
semantic model and deferred Airflow extension. A complete participant rehearsal
from an empty workspace has **not yet established that timing**, and actual CU
consumption has not been measured. Do not treat individual successful-run times
or the original Warehouse lab's timing as a promise for this route.

Keep the sample small, review changes before running, avoid duplicate builds
and leave all schedules disabled except during the observed scheduling demo.
Spark startup and Airflow startup/idle consume capacity even for small data.
Stop only your own lab resources, never a shared capacity or another person's
work. Use actual Capacity Metrics if a consumption figure is required; unknown
usage is not zero.

The Small pool is a compute configuration, not an always-on Airflow pool.
`threads=1` limits dbt concurrency, not Spark cluster size. Check the actual
Spark session allocation rather than inferring it from a saved pool setting.
Both tested sessions reported one 4-vCore / 28-GB driver and one executor
of the same size: **8 Spark vCores in total**, not one 4-vCore node.
The previous workspace default pool was restored after verification; no
Airflow runtime or schedule was started for this test.

## Remaining readiness checks

Before calling this a proven 50-minute, low-capacity lab, rehearse the complete
participant route, including permissions, item creation, imports and Spark
startup; measure actual CU usage. Confirm that participants can create the
small pool or have a workspace admin available. The optional semantic model
is not part of the verified native dbt path. Airflow validation is deliberately
deferred, not a prerequisite blocking this core session.

## Editing the starter

Edit the root `dbt_project.yml` / `models/` and the `sql/` files, then regenerate
the downloads using Python's standard library:

```powershell
python tools\build_notebook.py
python tools\package_dbt.py
python -m unittest discover -s tests -v
```

Keep local authentication profiles, access tokens, logs and generated dbt output
out of the project ZIP and repository.

The two skill snapshots come from the reviewed local Skills for Fabric
contribution. To refresh them from an intentionally selected checkout:

```powershell
python tools\bundle_skills.py --source D:\path\to\skills-for-fabric
```

The bundler keeps shared Fabric documentation links pointing to upstream
documentation, rather than shipping broken `../../common/` paths.

## Documentation and attribution

- [Native dbt adapters and runtime](https://learn.microsoft.com/fabric/data-factory/dbt-job-overview#supported-adapters-and-runtime)
- [Lakehouse-only dbt pattern](https://learn.microsoft.com/fabric/data-factory/common-dbt-job-patterns#pattern-4-lakehouse-only-medallion)
- [Configure a native dbt Job](https://learn.microsoft.com/fabric/data-factory/dbt-job-configure)
- [Airflow workspace identity](https://learn.microsoft.com/fabric/data-factory/apache-airflow-jobs-workspace-identity)
- [Airflow compute and scheduling trade-offs](https://learn.microsoft.com/fabric/data-factory/apache-airflow-compute)

The SQL folder and starter ZIP originate from
[Microsoft's dbt-fabric-hol](https://github.com/microsoft/dbt-fabric-hol),
revision `ad887d50f57ce9d29b6c74c6eeadac7a5c4041c6`. SQL dialect, ingestion,
source qualification and materializations have been adapted for Lakehouse.
The original copyright is preserved under the included [MIT license](LICENSE).
The adapted skill snapshots retain Skills for Fabric's separate
[MIT license](skills/LICENSE).
