---
title: Quan hệ, quan hệ tương đương và thứ tự
source: content/F1-proofs/06-relations/index.md
source_hash: "12ddf9f2"
translator: agent
reviewed_by: ""
---

Lúc 10 giờ, một người bạn nói sẽ gọi cho bạn sau 4 tiếng nữa. Bạn biết cuộc gọi sẽ đến lúc 2 giờ, chứ không phải lúc 14 giờ. Mặt đồng hồ xem 14 và 2 là cùng một giờ, và 26 và $-10$ cũng vậy. @fig:clock-mod-12 quấn các số nguyên quanh mặt đồng hồ. Mọi số rơi vào cùng một vị trí tạo thành một “giờ”.

::: figure fig:clock-mod-12 {fig=f1-clock-mod-12 width=0.4}
Các số nguyên quấn quanh một mặt đồng hồ có các giờ từ 0 đến 11. Các số 2, 14, 26 và $-10$ rơi vào cùng một vị trí, vì chúng hơn kém nhau những bội của 12.
:::

Đồng hồ so sánh hai số nguyên và trả lời có hoặc không: chúng có rơi vào cùng một vị trí không? Một phép so sánh như vậy là một quan hệ. Quan hệ có mặt khắp nơi trong toán học: “$a < b$”, “$a$ chia hết $b$”, “tập $S$ là tập con của $T$”, “hai tam giác đồng dạng”. Trong chương này, một quan hệ là một tập các cặp, giống như một hàm là một tập các cặp ở Chương 5. Ta nghiên cứu kỹ hai loại quan hệ. Một quan hệ tương đương cho biết khi nào hai đối tượng là “như nhau đối với mục đích của ta”, như 14 và 2 trên mặt đồng hồ. Nó cắt một tập thành các lớp, và các lớp trở thành các phần tử của một tập mới. Một quan hệ thứ tự cho biết khi nào một đối tượng đứng “trước” một đối tượng khác, như $\leq$ với các số hay $\subseteq$ với các tập. Nó dẫn đến cận trên và cận trên nhỏ nhất, những khái niệm mà tập sách về giải tích dùng để mô tả các số thực.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một quan hệ dưới dạng một tập các cặp, một bảng gồm các số 0 và 1, và một đồ thị có hướng;
- xác định một quan hệ có phản xạ, đối xứng, phản đối xứng hay bắc cầu hay không, bằng một chứng minh hoặc một phản ví dụ;
- chứng minh một quan hệ là quan hệ tương đương và tìm các lớp tương đương của nó;
- chuyển qua lại giữa các quan hệ tương đương và các phân hoạch của một tập;
- kiểm tra một quy tắc trên một tập thương có xác định tốt hay không, và dựng các số nguyên từ các cặp số tự nhiên;
- vẽ biểu đồ Hasse của một thứ tự bộ phận hữu hạn;
- tìm các cận trên, cận trên nhỏ nhất, các phần tử tối đại và phần tử lớn nhất của một tập trong một thứ tự bộ phận.

## Kiến thức cần có

Bạn cần các kiến thức về tập hợp ở Chương 4, đặc biệt là tập con, tập lũy thừa (@def:power-set) và tích Descartes (@def:cartesian-product). Từ Chương 5, bạn cần hàm (@def:function), đồ thị của hàm (@def:graph-of-function), và các hàm đơn ánh, toàn ánh và song ánh. Từ Chương 1 đến Chương 3, bạn cần “với mọi”, “tồn tại”, phép kéo theo và các kiểu chứng minh chính. Ta dùng phép chia có dư của số nguyên đã học ở phổ thông, và cách nói “$a$ chia hết $b$”, viết là $a \mid b$: có một số nguyên $k$ với $b = ak$. Chương 8 chứng minh các sự kiện về phép chia.
