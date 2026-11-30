let
    Source = Csv.Document(File.Contents(TourismCsvPath), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"quarter", type text}, {"hotel_occupancy_pct", type number}, {"apartment_occupancy_pct", type number}, {"hotel_stay_nights", type number}, {"apartment_stay_nights", type number}, {"saudi_employees", Int64.Type}, {"non_saudi_employees", Int64.Type}}),
    Total = Table.AddColumn(Typed, "total_employees", each [saudi_employees] + [non_saudi_employees], Int64.Type)
in
    Total
