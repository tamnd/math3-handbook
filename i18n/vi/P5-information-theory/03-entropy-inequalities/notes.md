---
title: "Ghi chú"
source: content/P5-information-theory/03-entropy-inequalities/notes.md
source_hash: "31177dc0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1949, Lynn Loomis và Hassler Whitney chứng minh bất đẳng thức giữa một vật thể và các hình chiếu của nó [@loomiswhitney1949]. Bất đẳng thức của @sec:shea-han mang tên Te Sun Han, theo bài báo năm 1978 của ông [@han1978]. Bất đẳng thức của James Shearer xuất hiện năm 1986 trong một bài báo viết chung với Fan Chung, Ronald Graham và Peter Frankl, về các họ tập hợp có điều kiện trên các giao của chúng [@chung1986]. @exr:shea-triangle-families lấy từ bài báo đó.

Năm 1998, Ehud Friedgut và Jeff Kahn tìm ra số bản sao lớn nhất của một đồ thị trong một đồ thị có $m$ cạnh, sai khác một thừa số hằng [@friedgutkahn1998]. Noga Alon đã chứng minh cận trên trước đó, vào năm 1981 [@galvin2014, Mục 4]. Cận Kahn cho các tập độc lập có từ năm 2001 [@kahn2001], còn định lý của Zhao cho mọi đồ thị đều có từ năm 2010 [@zhao2010].

Lev Brègman chứng minh định lý của ông năm 1973, đúng như Henryk Minc đã nêu thành giả thuyết năm 1963. Jaikumar Radhakrishnan đưa ra chứng minh bằng entropy năm 1997 [@radhakrishnan1997].

Imre Ruzsa so sánh các tổng của các tập với các entropy vào năm 2009 [@ruzsa2009], và Terence Tao phát triển một lý thuyết về các tổng cho entropy vào năm 2010 [@tao2010]. Ruzsa chứng minh bất đẳng thức trong @exr:shea-three-sums, và cùng với Katalin Gyarmati và Máté Matolcsi, ông mở rộng bất đẳng thức này cho tổng của nhiều tập hơn [@gyarmati2010]. Timothy Gowers, Ben Green, Freddie Manners và Terence Tao chứng minh giả thuyết Marton cho các bit bằng ngôn ngữ này [@gowers2025].

Năm 1998, Zhen Zhang và Raymond Yeung công bố bất đẳng thức đầu tiên cho bốn biến không suy ra được từ các bất đẳng thức Shannon [@zhangyeung1998]. Ngày nay người ta biết thêm nhiều bất đẳng thức như vậy [@dougherty2011].

## Đi tiếp từ đây

D8 sẽ đi xa hơn với entropy của các tổng. D4 cần nhiều phép tô màu có các tổng gần bằng nhau, và D7 chặn các họ tập hợp bằng entropy của một hợp. Trong tin học, cận của @thm:shea-friedgut-kahn, với một bảng cho mỗi cạnh, hạn chế cỡ của một phép nối các bảng, như trong @ex:shea-tables. Trong cuốn này, các chương tiếp theo trở lại với các tệp dữ liệu và các kênh. Chương 10 có các bất đẳng thức cho tổng của các biến có mật độ.

## Sách khác

Yury Polyanskiy và Yihong Wu trình bày các bất đẳng thức Han và Shearer cùng với các ứng dụng của chúng trong tổ hợp [@polyanskiywu2025, Chương 1 và 8]. Thomas Cover và Joy Thomas trình bày các trung bình trên các tập con trong một chương về các bất đẳng thức [@coverthomas2006, Chương 17]. Các bài giảng của David Galvin chỉ nói về entropy và phép đếm, và chứng minh cận dưới của Friedgut và Kahn cùng với định lý Brègman [@galvin2014]. Cuốn sách của Noga Alon và Joel Spencer về phương pháp xác suất cũng có một mục về entropy [@alon2016].

## Lean

Mathlib có các đồng cấu và các bản sao có gán nhãn của các đơn đồ thị, các đồ thị đều, và permanent của một ma trận [@mathlib2026]. Các bất đẳng thức Han và Shearer, các cận của Kahn và Brègman, và entropy của các tổng chưa được tìm thấy trong Mathlib. @exr:shea-lean-projections chứng minh trường hợp ba hình chiếu mà không dùng entropy.
