---
title: "Ghi chú"
source: content/F9-forcing/11-descriptive-determinacy/notes.md
source_hash: "73e995b4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1905, Henri Lebesgue dùng việc hình chiếu của một tập Borel là một tập Borel, và ông coi đó là một điều hiển nhiên [@lebesgue1905]. Mười năm sau, Mikhail Suslin, một học trò của Nikolai Lusin ở Moskva, tìm ra lỗi sai. Trong bài báo ngắn năm 1917, ông định nghĩa các tập giải tích và phát biểu, không kèm chứng minh, rằng một tập là tập Borel nếu nó và phần bù của nó đều là tập giải tích [@suslin1917]. Lusin công bố các tính chất chính quy của các tập này trong cùng cuốn tạp chí [@lusin1917]. Suslin mất năm 1919. Năm 1925, Lusin và Wacław Sierpiński đưa ra các tập xạ ảnh, và chẳng bao lâu sau thì không thể đi tiếp được nữa. Mục 11.6 giải thích vì sao: năm 1938, Kurt Gödel thấy rằng $\mathbf{L}$ có một tập đơn giản không đo được. Định lý về tính tuyệt đối là của Joseph Shoenfield [@shoenfield1961]. Richard Mansfield chứng minh một định lý về tập hoàn hảo cho các tập $\boldsymbol{\Sigma}^1_2$ [@mansfield1970].

Stanisław Mazur nghĩ ra trò chơi của Mục 11.8 trước Chiến tranh thế giới thứ hai, và Stefan Banach tìm ra định lý về trò chơi đó. Chứng minh đầu tiên được công bố cho một dạng tổng quát là của John Oxtoby [@oxtoby1957]. Năm 1953, David Gale và Frank Stewart chứng minh định lý về các trò chơi mở và chỉ ra rằng không phải mọi trò chơi đều là trò chơi xác định [@galestewart1953]. Morton Davis giải các trò chơi $\boldsymbol{\Sigma}^0_3$ và viết ra trò chơi tập hoàn hảo [@mortondavis1964]. Jan Mycielski và Hugo Steinhaus đề nghị tiên đề xác định vào năm 1962 [@mycielskisteinhaus1962]. Bản số đo được xuất hiện trong lĩnh vực này vào năm 1970 với định lý của Donald Martin [@martin1970], và năm năm sau ông chứng minh tính xác định Borel mà không cần bản số đo được [@martin1975].

## Đi tiếp từ đây

Cuốn F17 nghiên cứu các tập số thực định nghĩa được, và cuốn F16 nghiên cứu các bản số lớn của Mục 11.9. Tính tuyệt đối ở Mục 11.5 là một công cụ trong mọi phần của lý thuyết tập hợp có dùng forcing.

## Sách khác

Cuốn [@kechris1995] là sách chuẩn về các tập Borel, các tập giải tích và các trò chơi của chúng. Cuốn [@moschovakis2009] đi tiếp đến các tập xạ ảnh và tính xác định, và kể lại lịch sử một cách chi tiết. Về con đường từ các bản số lớn đến tính xác định, xem [@kanamori2003, Chapter 6]. Các phần trình bày ngắn hơn có trong [@jech2003, Chapters 11, 25 and 33]. Độ đo và phạm trù đứng cạnh nhau trong [@oxtoby1980].

Mathlib có các tập giải tích với tên `MeasureTheory.AnalyticSet`, định lý tách của Lusin với tên `MeasureTheory.AnalyticSet.measurablySeparable`, và định lý Suslin với tên `MeasureTheory.AnalyticSet.measurableSet_of_compl` [@mathlib2026]. Ở đó một tập có tính chất Baire là một `BaireMeasurableSet`. Định lý về tập hoàn hảo có ở đó cho các tập đóng. Sven Manthe đã hình thức hóa chứng minh của tính xác định Borel trong Lean [@manthe2026].
