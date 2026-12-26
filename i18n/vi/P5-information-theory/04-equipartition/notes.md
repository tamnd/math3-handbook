---
title: "Ghi chú"
source: content/P5-information-theory/04-equipartition/notes.md
source_hash: "7b954bed"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1948, Claude Shannon phát biểu tính chất phân hoạch đều cho các chữ cái độc lập và cho các nguồn Markov, và ông dùng tính chất này để đếm các từ mà một nguồn tạo ra [@shannon1948]. Brockway McMillan chứng minh sự hội tụ theo trung bình cho mọi nguồn ergodic vào năm 1953 [@mcmillan1953]. Leo Breiman chứng minh sự hội tụ với xác suất một vào năm 1957 [@breiman1957]. John Birch nghiên cứu các xấp xỉ của entropy của một hàm của một xích Markov vào năm 1962 [@birch1962].

Volker Strassen đưa ra số hạng hiệu chỉnh cỡ $\sqrt n$ tại một hội nghị năm 1962. Ioannis Kontoyiannis và Sergio Verdú chứng minh lại kết quả này vào năm 2014, với một số bước của chứng minh được làm theo cách khác [@kontoyiannisverdu2014]. Với các kênh, Yury Polyanskiy, Vincent Poor và Verdú tìm ra một số hạng hiệu chỉnh cùng dạng vào năm 2010, với các cận cho những khối ngắn [@polyanskiy2010]. Các con số cho tiếng Anh trong @sec:aepr-ergodic lấy từ bài báo năm 1951 của Shannon [@shannon1951].

## Đi tiếp từ đây

Chương 5 biến các từ điển hình thành các mã có độ dài trung bình gần với entropy. Chương 6 tìm các mã không cần phỏng đoán gì về nguồn. Chương 7 và Chương 9 dùng các cặp từ điển hình để gửi thông điệp qua một kênh có nhiễu, và ở đó lại xuất hiện một số hạng hiệu chỉnh cỡ $\sqrt n$. Chương 11 cần kích thước của một hình cầu. P3 dùng các kiểu cho định lý Sanov, trong Chương 8 của tập đó. N16 chứng minh định lý của Shannon, McMillan và Breiman và trình bày entropy của các phép biến đổi.

## Sách khác

Thomas Cover và Joy Thomas trình bày tính chất phân hoạch đều, tốc độ entropy và các kiểu [@coverthomas2006, Chương 3, 4 và 11]. Imre Csiszár và János Körner xây dựng cả cuốn sách của họ trên các kiểu [@csiszarkorner2011, Chương 1 và 2]. Paul Shields nghiên cứu các nguồn ergodic bằng cách đếm các khối, gần với @def:aepr-ergodic [@shields1996].

## Lean

Mathlib có `Nat.choose`, `Nat.multinomial` và entropy nhị phân `Real.binEntropy` tính bằng nat [@mathlib2026]. Mathlib cũng có một luật mạnh số lớn. Tính chất phân hoạch đều, các kiểu và tốc độ entropy chưa được tìm thấy trong Mathlib.
