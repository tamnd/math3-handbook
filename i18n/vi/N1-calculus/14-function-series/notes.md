---
title: Ghi chú
source: content/N1-calculus/14-function-series/notes.md
source_hash: "83d0e26c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong cuốn Cours d'analyse năm 1821, Augustin-Louis Cauchy phát biểu rằng tổng của một chuỗi hội tụ các hàm liên tục là hàm liên tục [@bradley2009]. Năm 1826, Niels Henrik Abel chỉ ra rằng một chuỗi các hàm sin trong công trình của Fourier là một phản ví dụ, vì tổng của nó có bước nhảy. Bradley và Sandifer bàn về định lý này và lời phản bác trong phần chú thích của bản dịch [@bradley2009]. Giả thiết còn thiếu là sự hội tụ đều. Karl Weierstrass nghiên cứu nó và biến nó thành một công cụ chuẩn trong các bài giảng của ông ở Berlin từ năm 1856 [@oconnor1998w]; tiêu chuẩn M mang tên ông.

Ulisse Dini chứng minh định lý (@prop:fs-dini) trong cuốn sách năm 1878 của ông về cơ sở của lý thuyết hàm biến thực [@oconnor2000u].

Weierstrass trình bày hàm liên tục không có đạo hàm của mình trước Viện Hàn lâm Berlin năm 1872. Paul du Bois-Reymond công bố nó năm 1875 [@duboisreymond1875]. Weierstrass cần $b$ là một số nguyên lẻ và $ab > 1 + 3\pi/2$; năm 1916, G. H. Hardy chứng minh rằng $0 < a < 1$ và $ab \ge 1$ là đủ [@hardy1916]. Teiji Takagi công bố hàm đơn giản hơn của @sec:fs-nowhere-differentiable năm 1903, và về sau nó được tìm lại vài lần; Allaart và Kawamura tổng quan lịch sử và các tính chất của nó [@allaart2012].

Weierstrass chứng minh định lý xấp xỉ năm 1885, bằng các tích phân với hàm $e^{-x^2}$. Năm 1912, Sergei Bernstein đưa ra chứng minh của @sec:fs-approximation, với một lập luận xác suất: các lần tung đồng xu của @def:bernstein-polynomial. Pinkus mô tả các chứng minh này và nhiều chứng minh khác [@pinkus2000]. Khoảng năm 1960, Paul de Casteljau ở Citroën và Pierre Bézier ở Renault dùng cơ sở Bernstein để thiết kế hình dạng thân xe; thuật toán de Casteljau có từ năm 1959 [@farouki2012].

## Đi tiếp từ đây

Chương 15 áp dụng tiêu chuẩn M cho chuỗi lũy thừa $\sum a_k x^k$: chúng hội tụ đều trên mỗi khoảng đóng nằm trong khoảng hội tụ, nên tổng của chúng liên tục. Theo @cor:fs-termwise, có thể lấy tích phân và đạo hàm chúng từng số hạng. Chương 16 định nghĩa $\exp$, $\sin$ và $\cos$ là những tổng như vậy và tìm đạo hàm của chúng theo cách này. Trong các tập sau, chuẩn đều trở thành chuẩn của không gian các hàm liên tục trên $[a, b]$, và @prop:uniform-cauchy nói rằng không gian này đầy đủ. Định lý xấp xỉ Weierstrass phát triển thành định lý Stone-Weierstrass, trong đó các đa thức được thay bằng những họ hàm khác, và chuỗi Fourier đặt ra các câu hỏi của chương này cho tổng của các hàm sin và côsin. Đa thức Bernstein và thuật toán de Casteljau là nền tảng của đường cong Bézier trong các chương trình vẽ và trong thiết kế phông chữ.

## Sách khác

Rudin [@rudin1976, Chương 7] trình bày toàn bộ chương này ở dạng cô đọng. Định lý 7.13 của ông là định lý Dini. Định lý 7.18 của ông đưa ra một hàm không khả vi tại bất kỳ điểm nào, xây dựng từ hàm răng cưa ở các tỉ lệ $4^{-n}$, và Định lý 7.26 của ông là định lý xấp xỉ, chứng minh bằng các tích phân với các nhân đa thức. Abbott [@abbott2015, Chương 6] bàn kỹ từng sự mất mát của @sec:fs-pointwise, và Mục 5.4 của ông xây dựng một hàm răng cưa gần với hàm Takagi. Spivak [@spivak2008, Chương 24] trình bày hội tụ đều với mục đích hướng tới chuỗi lũy thừa. Pinkus [@pinkus2000] là một cuốn lịch sử dễ đọc về xấp xỉ bằng đa thức, và Farouki [@farouki2012] theo dõi cơ sở Bernstein từ năm 1912 đến đồ họa máy tính.
