---
title: "Phương pháp đại số tuyến tính"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/index.md
source_hash: "b81fd46b"
translator: agent
reviewed_by: ""
---

Một thị trấn có sáu người, và họ thích lập câu lạc bộ. Thị trưởng chỉ cho phép các câu lạc bộ có một số lẻ thành viên, và hai câu lạc bộ bất kỳ phải có một số chẵn thành viên chung. Có thể có bao nhiêu câu lạc bộ? Một thị trưởng thứ hai muốn mỗi câu lạc bộ có một số chẵn thành viên, còn mọi điều khác giữ nguyên. @fig:ldim-opening cho thấy một danh sách câu lạc bộ dài nhất theo mỗi luật.

::: figure fig:ldim-opening {fig=d7-ldim-opening width=1}
Các danh sách câu lạc bộ dài nhất cho sáu người $1, \dots, 6$. Mỗi hàng là một câu lạc bộ, và một ô được tô là một thành viên. Bên trái, mọi kích thước đều lẻ và hai hàng bất kỳ có một số chẵn ô chung. Có 6 câu lạc bộ. Bên phải, mọi kích thước đều chẵn, với cùng luật cho hai hàng. Có 8 câu lạc bộ, và một trong số đó rỗng.
:::

Hai luật trông gần như nhau, nhưng hai câu trả lời thuộc hai loại khác nhau. Với $n$ người, luật thứ nhất cho phép không quá $n$ câu lạc bộ, còn luật thứ hai cho phép $2^{\lfloor n/2 \rfloor}$ câu lạc bộ. Với $n = 100$, đó là 100 câu lạc bộ và hơn $10^{15}$ câu lạc bộ.

Chứng minh của cận thứ nhất chỉ dài ba dòng. Một câu lạc bộ trở thành một vectơ có một thành phần cho mỗi người. Luật nói rằng các vectơ này độc lập tuyến tính, và một không gian $n$ chiều có không quá $n$ vectơ độc lập. Đó là toàn bộ phương pháp của chương này. Ta gán cho mỗi đối tượng một vectơ, một đa thức hoặc một hàng của ma trận, ta dùng luật để chứng minh tính độc lập, và ta tính một số chiều. Phương pháp này thường cho câu trả lời chính xác ở những chỗ mà phép đếm chỉ cho đúng cỡ.

Cùng ý tưởng đó đi xa hơn nhiều so với các câu lạc bộ. Nó cho các đồ thị tường minh không có clique lớn và không có tập độc lập lớn. Nó cho thấy trực giác từ mặt phẳng dễ làm ta lạc lối trong không gian nhiều chiều. Mỗi tập có đường kính 1 trong mặt phẳng chia được thành ba phần có đường kính nhỏ hơn. Trong không gian 1325 chiều, có một tập hữu hạn mà 1326 phần như vậy vẫn chưa đủ.

## Mục tiêu

Học xong chương này, bạn có thể:

- chuyển một luật về giao của các tập thành tính độc lập tuyến tính, trên $\mathbb{F}_2$, trên $\mathbb{F}_p$ hoặc trên $\mathbb{R}$;
- chứng minh rằng $K_n$ không phải là hợp của ít hơn $n - 1$ đồ thị hai phía đầy đủ đôi một không có cạnh chung;
- chặn kích thước của một tập điểm có hai khoảng cách bằng một không gian đa thức;
- chứng minh các cận của Ray-Chaudhuri và Wilson và của Frankl và Wilson bằng các ma trận bao hàm;
- dựng các đồ thị Ramsey, các tập cần nhiều phần có đường kính nhỏ hơn, và một cận dưới cho sắc số của không gian;
- chặn số các cặp tập lệch bằng định thức, và tìm các đồ thị bão hòa yếu nhỏ nhất;
- tính hạng trên một trường nguyên tố và kiểm tra mọi điều trên trong các trường hợp nhỏ.

## Kiến thức cần có

Từ A1, bạn cần [[linear-independence|độc lập tuyến tính]], [[dimension|số chiều]], [[rank-of-matrix|hạng]] của ma trận, định thức, và không gian vectơ trên trường $\mathbb{F}_p$ (@sec:other-fields). Từ D1, bạn cần [[ramsey-number|số Ramsey]] và [[chromatic-number|sắc số]]. Từ Chương 6 của tập này, bạn cần ngôn ngữ của các họ tập hợp, và trong @sec:ldim-intersections ta so sánh với @thm:sset-ekr. @sec:ldim-skew-pairs tiếp nối các cặp tập của D4 (@thm:fmm-set-pairs). Chương này không cần chương nào khác của tập.
