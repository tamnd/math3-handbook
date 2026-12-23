---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/05-entropy-method/notes.md
source_hash: "2cc6e3fb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bradley Efron và Charles Stein chứng minh bất đẳng thức Efron-Stein cho các hàm đối xứng năm 1981, trong một bài báo về phương pháp jackknife [@efronstein1981]. Michael Steele đưa ra dạng cho các hàm bất kỳ năm 1986 [@steele1986].

Leonard Gross chứng minh bất đẳng thức Sobolev lôgarit năm 1975 [@gross1975]. Chứng minh của ông bắt đầu với hai điểm rồi đi qua hình lập phương và định lý giới hạn trung tâm, như trong @sec:lsi-gross. Ông cũng chứng tỏ rằng một bất đẳng thức như vậy tương đương với các cận giống như cận của @exr:lsi-hypercontractive. Aline Bonami đã chứng minh các cận loại này cho hình lập phương từ năm 1970 [@bonami1970].

Lập luận của Ira Herbst nằm trong một bức thư gửi Gross. Lập luận này được in lần đầu trong một bài báo của Brian Davies và Barry Simon năm 1984 [@daviessimon1984]. Michel Ledoux dùng nó cùng với entropy của các phân phối tích để chứng minh một số bất đẳng thức của Talagrand [@ledoux1997].

Katalin Marton dùng ghép cặp và entropy tương đối cho sự tập trung năm 1986 [@marton1986; @marton1996]. Phương sai của giá trị lớn nhất của các biến Gauss là một ví dụ về sự siêu tập trung (superconcentration), chủ đề của cuốn sách [@chatterjee2014].

## Đi tiếp từ đây

Chương 8 dùng @thm:lsi-herbst cho cận trên đúng của các quá trình Gauss. P5 dùng bất đẳng thức của @exr:lsi-subadditivity cho entropy của các nguồn. Các bất đẳng thức Sobolev lôgarit còn chặn thời gian trộn của các xích Markov, chủ đề của P14. N21 trình bày chi phí vận tải.

## Sách khác

Stéphane Boucheron, Gábor Lugosi và Pascal Massart trình bày đầy đủ phương pháp entropy [@boucheron2013]. Các chứng minh của chúng tôi trong @sec:lsi-self-bounding dựa theo Chương 6 của cuốn sách đó. Michel Ledoux nối entropy, vận tải và đẳng chu với nhau [@ledoux2001]. Dominique Bakry, Ivan Gentil và Ledoux nghiên cứu các bất đẳng thức này cho các quá trình khuếch tán [@bakrygentilledoux2014].

## Lean

Mathlib có entropy tương đối với tên `InformationTheory.klDiv`, cùng với định lý `InformationTheory.klDiv_eq_zero_iff` [@mathlib2026]. Chúng tôi không tìm thấy ở đó phiếm hàm entropy và các bất đẳng thức của chương này. Chúng tôi dự định thêm @lem:lsi-two-points và @thm:lsi-efron-stein cho hai biến làm các liên kết mới.
