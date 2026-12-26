---
title: "Ghi chú"
source: content/P5-information-theory/02-divergence-information/notes.md
source_hash: "f6a9d3a3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Solomon Kullback và Richard Leibler đưa ra độ phân kỳ vào năm 1951, như là thông tin trung bình trong một mẫu để phân biệt hai giả thuyết [@kullback1951]. Một năm sau, Herman Chernoff tìm ra số mũ cho sai số lớn hơn trong hai sai số [@chernoff1952]. Bổ đề của @sec:mutu-testing mang tên Charles Stein.

Năm 1957, Edwin Jaynes đề xuất chọn phân phối có entropy lớn nhất khi chỉ biết một vài trung bình, và ông rút ra các phân phối Gibbs của vật lý theo cách này [@jaynes1957]. Imre Csiszár nghiên cứu phân phối gần nhất trong một tập lồi vào năm 1975 và đem lại cho bất đẳng thức @eq:mutu-pythagoras vị trí xứng đáng [@csiszar1975].

Năm 1976, Rudolf Ahlswede và Peter Gács nghiên cứu xem một kênh làm co các độ phân kỳ với hệ số bao nhiêu [@ahlswedegacs1976]. Năm 1999, William Evans và Leonard Schulman dùng các hệ số như vậy cho các mạch có những bộ phận bị nhiễu [@evansschulman1999].

## Đi tiếp từ đây

Chương 3 dùng các quy tắc dây chuyền cho các bất đẳng thức trong tổ hợp. Chương 7 lấy giá trị lớn nhất của $I(p, W)$ theo $p$, đó là dung lượng của một kênh. Chương 8 chứng minh các cận dưới cho các kênh bằng bất đẳng thức xử lý dữ liệu. Chương 11 lấy giá trị nhỏ nhất của $I(p, W)$ theo $W$, cho một bản sao của dữ liệu với số lỗi bị hạn chế. Trong P3, định lý Sanov (Chương 8) cho xác suất để các tần suất của một mẫu rơi vào một tập các phân phối, và số mũ của xác suất này là độ phân kỳ nhỏ nhất.

## Sách khác

Thomas Cover và Joy Thomas trình bày mọi chủ đề của chương này, trừ sự co [@coverthomas2006, Chương 2, 11 và 12]. Yury Polyanskiy và Yihong Wu trình bày nhiều độ phân kỳ cùng một lúc, và có một chương về bất đẳng thức xử lý dữ liệu mạnh [@polyanskiywu2025, Chương 2, 3, 7 và 33]. Imre Csiszár và János Körner đưa ra các dạng chặt cho các tập hữu hạn [@csiszarkorner2011, Chương 1 và 3].

## Lean

Mathlib có độ phân kỳ của hai độ đo hữu hạn dưới tên `InformationTheory.klDiv`, tính bằng nat và nhận giá trị trong $[0, \infty]$ [@mathlib2026]. Mathlib chứng minh trường hợp dấu bằng, một quy tắc dây chuyền, và bất đẳng thức xử lý dữ liệu cho các ánh xạ và các hạch. Thông tin tương hỗ, sự co do nhiễu, bổ đề Stein và các phân phối có entropy lớn nhất chưa được tìm thấy trong Mathlib.
