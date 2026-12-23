---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/03-monovariants/summary.md
source_hash: "2c089c5c"
translator: agent
reviewed_by: ""
---

- Một [[monovariant|đơn biến]] là một đại lượng mà mọi nước đi đều thay đổi theo một chiều (@def:mono-monovariant). Một bất biến cho biết một quá trình không thể đi tới đâu. Một đơn biến cho biết quá trình không thể tiếp diễn mãi mãi, và nó kết thúc ra sao.
- Đơn biến thường làm việc cùng một bất biến. Trong quá trình đổi dấu, tổng tăng ở mỗi nước đi và tổng các giá trị tuyệt đối chặn nó lại (@prop:mono-signs).
- Một đơn biến ngặt với giá trị trong các số tự nhiên làm dừng mọi quá trình, sau nhiều nhất số nước đi bằng giá trị ban đầu của nó (@thm:mono-stops). Chứng minh là nguyên lý sắp thứ tự tốt.
- Trong trò chơi ngũ giác của IMO 1986, với mỗi đỉnh hãy lấy hiệu của hai số kề với nó, và cho $f$ là tổng các bình phương của năm hiệu này. Một bước tại số $y < 0$ làm $f$ giảm đúng $2 \lvert y \rvert S$, trong đó $S > 0$ là tổng của năm số. Vậy quá trình dừng (@prop:mono-pentagon).
- Một trọng số trên các ô của bàn cờ có thể loại trừ một mục tiêu. Với trọng số $x^d$ và $x^2 + x = 1$, không cú nhảy nào làm tăng trọng số của những người lính của Conway. Nửa mặt phẳng nặng đúng 1, nên không đội quân hữu hạn nào đạt tới hàng 5 (@prop:mono-conway).
- Các danh sách số tự nhiên có độ dài cố định không có chuỗi giảm vô hạn theo thứ tự từ điển (@thm:mono-lex-wellfounded), nên một danh sách có thể là một đơn biến. Nó chứng minh rằng một quá trình dừng, nhưng không cho cận nào về độ dài của quá trình.
- Miền giá trị của một đơn biến chặn số bước. Trong những đồng xu của IMO 2019, đồng xu cuối cho $L(C'\mathrm{T}) = L(C')$ và $L(C'\mathrm{H}) = L(\overline{C'}) + n$, và số bước trung bình là $n(n + 1)/4$ (@prop:mono-bath).
- Một đơn biến tự nhiên không bao giờ tăng thì không đổi từ một nước đi nào đó trở đi, và các nước đi giữ nó cố định cho thấy quá trình kết thúc ra sao. Trong những đồng xu của IMO 2022, số khối cho đáp số $n \le k \le \lceil 3n/2 \rceil$ (@prop:mono-oslo).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{C}$ | hàng đồng xu $C$ đọc từ phải sang trái, với mọi đồng xu bị lật | @sec:mono-how-long |
