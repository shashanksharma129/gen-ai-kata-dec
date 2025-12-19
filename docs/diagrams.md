# Data Processing Architecture Diagram

```mermaid
graph TD
    %% Nodes
    subgraph Input_Data [Input Data Sources]
        Tickets[tickets 1.csv]
        Effort[effort 1.csv]
    end

    subgraph Data_Handler [src/data_handler.py]
        Load[load_data]
        Validate[validate_columns]
        CleanT[clean_ticket_data]
        CleanE[clean_effort_data]
        
        Load --> Validate
        Validate --> CleanT
        Validate --> CleanE
    end

    subgraph KPI_Engine [src/kpi_engine.py]
        Vol[compute_volume_metrics]
        SLA[compute_sla_compliance]
        ResTime[compute_avg_resolution_time]
        Reopen[compute_reopen_rate]
        Backlog[compute_backlog]
        CSAT[compute_csat_metrics]
        Prod[compute_productivity_metrics]
    end

    subgraph Application_Logic [src/app.py]
        Auth[Authentication & Role Check]
        Filters[Sidebar Filters]
        State[Session State]
        
        Auth --> State
        State --> Filters
    end

    subgraph Dashboard_Views [UI Rendering]
        ViewVol[Volume & Distribution]
        ViewSLA[SLA & Performance]
        ViewCSAT[CSAT View]
        ViewAgent[Agent Performance]
        ViewExec[Management Summary]
    end

    subgraph Exports [Outputs]
        CSV[CSV Export]
        Excel[Excel Export]
    end

    %% Edges / Data Flow
    Tickets --> Load
    Effort --> Load

    CleanT --> Filters
    CleanE --> Filters

    Filters --> |Filtered Data| Vol
    Filters --> |Filtered Data| SLA
    Filters --> |Filtered Data| ResTime
    Filters --> |Filtered Data| Reopen
    Filters --> |Filtered Data| Backlog
    Filters --> |Filtered Data| CSAT
    Filters --> |Filtered Data| Prod

    Vol --> ViewVol
    Vol --> ViewExec

    SLA --> ViewSLA
    SLA --> ViewExec
    ResTime --> ViewSLA
    Reopen --> ViewVol
    Backlog --> ViewVol
    Backlog --> ViewSLA

    CSAT --> ViewCSAT
    CSAT --> ViewExec

    Prod --> ViewAgent
    Prod --> ViewExec

    Filters --> |Filtered Data| CSV
    Filters --> |Filtered Data| Excel

    %% Styling
    style Input_Data fill:#f9f,stroke:#333,stroke-width:2px
    style Data_Handler fill:#bbf,stroke:#333,stroke-width:2px
    style KPI_Engine fill:#dfd,stroke:#333,stroke-width:2px
    style Application_Logic fill:#fdd,stroke:#333,stroke-width:2px
    style Dashboard_Views fill:#ddf,stroke:#333,stroke-width:2px
```
