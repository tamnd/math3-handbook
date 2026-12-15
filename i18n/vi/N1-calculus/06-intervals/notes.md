---
title: Ghi chú
source: content/N1-calculus/06-intervals/notes.md
source_hash: "94c859f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bernard Bolzano chứng minh định lý giá trị trung gian trong một bài báo năm 1817. Tên bài báo nói rõ đây là một chứng minh thuần túy giải tích: ông muốn một chứng minh không dùng hình học và không dùng trực giác về chuyển động, chỉ dùng các tính chất của số [@russ1980]. Để có điểm $c$, ông cần một dạng của tính đầy đủ, và ông lấy cận trên đúng của một tập bị chặn, gần với phương pháp của @sec:int-evt [@oconnor2005b]. Chứng minh bằng chia đôi trong @sec:int-ivt thì dùng tính chất khoảng lồng nhau của Chương 1.

Karl Weierstrass đưa các chứng minh của chương này thành chuẩn mực trong các bài giảng của ông ở Berlin [@oconnor1998w]. Phương pháp chọn một dãy con hội tụ của ông, định lý Bolzano-Weierstrass của Chương 3, là công cụ trong các chứng minh của định lý giá trị lớn nhất nhỏ nhất và của định lý Heine-Cantor.

Ý tưởng về tính liên tục đều xuất hiện lần đầu trong các bài giảng của Lejeune Dirichlet năm 1854, trong đó ông chứng minh rằng một hàm liên tục trên một khoảng đóng và bị chặn thì liên tục đều; các bài giảng này đến năm 1904 mới được xuất bản. Eduard Heine công bố định nghĩa và định lý vào năm 1872 [@oconnor2006h]. Ngày nay định lý mang tên ông cùng với tên của Georg Cantor.

Định lý về dây cung trong @prop:int-half-chord và @exr:int-universal-chord là định lý dây cung phổ dụng. Năm 1934, Paul Lévy chứng minh rằng các độ dài $1/n$ chính là những độ dài mà mọi đồ thị như vậy đều có [@levy1934]. Boas trình bày ngắn gọn về kết quả này [@boas1996].

## Đi tiếp từ đây

Chương 8 chứng minh định lý Rolle bằng @thm:extreme-value: một hàm với $f(a) = f(b)$ đạt giá trị lớn nhất hoặc giá trị nhỏ nhất tại một điểm bên trong $(a, b)$, và đạo hàm bằng không tại đó. Định lý giá trị trung bình suy ra từ đó, và cùng với nó là cách tìm giá trị lớn nhất, nhỏ nhất trong @pit:int-evt-location. Chương 10 dùng @thm:heine-cantor để chứng minh rằng mỗi hàm liên tục trên $[a, b]$ có tích phân Riemann. Chương 13 so sánh phương pháp chia đôi với những phương pháp giải phương trình nhanh hơn, như phương pháp Newton, phương pháp này làm số chữ số đúng tăng khoảng gấp đôi sau mỗi bước nhưng cần đạo hàm và một điểm xuất phát tốt. Chương 16 áp dụng @thm:continuous-inverse cho $\exp$, $\sin$ và $\tan$, và từ đó có tính liên tục của $\ln$, $\arcsin$ và $\arctan$.

## Sách khác

Spivak [@spivak2008, Chương 7 và 8] phát biểu định lý giá trị trung gian, bổ đề về tính bị chặn và định lý giá trị lớn nhất nhỏ nhất trước, dùng chúng, rồi mới chứng minh chúng sau tính chất cận trên đúng. Abbott [@abbott2015, Mục 4.4 và 4.5] chứng minh các định lý này cho tập compact, một khái niệm bao gồm các khoảng đóng và bị chặn, còn Rudin [@rudin1976, Chương 4] làm điều đó trong không gian mêtric. Boas [@boas1996] tập hợp nhiều ví dụ về các hàm có tính chất giá trị trung gian nhưng không liên tục.
