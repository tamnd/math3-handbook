---
title: "Dưới một đường cong có bao nhiêu diện tích? Cộng các hình chữ nhật"
source: content/S24-precalculus/10-area-rectangles/index.md
source_hash: "8a797aab"
translator: agent
reviewed_by: ""
---

Vẽ hình vuông đơn vị, với các đỉnh $(0, 0)$ và $(1, 1)$, và parabol $y = x^2$ bên trong nó. Parabol cắt hình vuông thành hai mảnh. Phần nào của hình vuông nằm dưới parabol, và phần đó lớn bao nhiêu? Đường chéo $y = x$ nằm trên parabol, nên miền dưới parabol nhỏ hơn tam giác dưới đường chéo, có diện tích $\frac12$. Nhưng nhỏ hơn bao nhiêu? Không công thức nào ở trường cho diện tích của một miền có một cạnh cong, trừ hình tròn, và ngay cả ở đó công thức cũng cần đến giới hạn. Archimedes đã trả lời câu hỏi này hơn hai nghìn năm trước. Câu trả lời đúng bằng $\frac13$, và chương này chỉ ra vì sao.

::: figure fig:are-opening {fig=s24-are-opening width=0.42}
Parabol $y = x^2$ trong hình vuông đơn vị. Miền dưới nó được tô đậm, và đường chéo nét đứt chia đôi hình vuông. Diện tích phần tô đậm là bao nhiêu?
:::

@fig:are-opening thể hiện câu hỏi. Ý tưởng của câu trả lời vừa cũ vừa đơn giản: cắt miền thành các dải mỏng, thay mỗi dải bằng một hình chữ nhật, và cộng diện tích các hình chữ nhật. Tổng không phải là diện tích, nhưng nó tiến lại gần, và các dải càng mỏng thì nó càng gần. Với các công thức tính tổng các bình phương và các lập phương từ S20 và giới hạn của Chương 8, ta biến chữ “tiến lại gần” thành một giá trị chính xác. Cũng các tổng ấy tính được một quãng đường từ đồng hồ tốc độ, và tính được số $\ln 2$.

::: note {for=teachers}
@sec:are-rectangles định nghĩa tổng trái và tổng phải, chỉ ra rằng chúng kẹp diện tích của một hàm đồng biến, và chứng minh rằng khoảng cách giữa chúng là $\frac{(f(b) - f(a))(b - a)}{n}$. @sec:are-sums dùng tổng các bình phương và các lập phương của S20 và định lý kẹp của Chương 8 để tìm chính xác diện tích dưới $x^2$ và $x^3$. Mục này chứng minh định lý của Archimedes về hình viên phân parabol và tìm diện tích dưới $\frac1x$ từ 1 đến 2 là $\ln 2$. @sec:are-midpoint-trapezoid so sánh tổng điểm giữa và tổng hình thang, có sai số co lại như $\frac{1}{n^2}$. @sec:are-distance đọc diện tích dưới một đồ thị vận tốc như một quãng đường và đưa vào diện tích có dấu. @sec:are-area-function cho đầu mút phải di chuyển, và chỉ ra rằng hệ số góc của hàm diện tích là độ cao của đường cong. Chương này không bao giờ dùng các từ “tích phân” hay “nguyên hàm”: đó là việc của N1. Ta thừa nhận rằng một miền giới hạn bởi một đường cong có diện tích, với hai tính chất của S3. Các lỗi thường gặp là coi tổng trái là cận dưới với mọi hàm số và tính hai đầu của tổng hình thang với trọng số đầy đủ. Học sinh cũng hay nhầm diện tích có dấu với tổng quãng đường.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính tổng trái và tổng phải của một hàm số trên một đoạn với $n$ dải, và chặn sai số của mỗi tổng với một hàm đồng biến hay nghịch biến;
2. tìm diện tích chính xác dưới $x$, $x^2$ và $x^3$ như giới hạn của các tổng, và chứng minh định lý của Archimedes về diện tích hình viên phân parabol;
3. tính tổng điểm giữa và tổng hình thang, và giải thích vì sao sai số của chúng co lại nhanh hơn nhiều so với sai số của tổng trái và tổng phải;
4. tìm một quãng đường từ một đồ thị hay một bảng vận tốc, và phân biệt diện tích có dấu với tổng diện tích;
5. mô tả hàm diện tích của một đường cong, và giải thích vì sao hệ số góc của nó tại $x$ là độ cao của đường cong tại $x$.

## Kiến thức cần có

Từ S3 bạn cần [[area|diện tích]], với quy tắc rằng một miền nằm trong một miền khác thì không có diện tích lớn hơn và diện tích các mảnh cộng lại được. Từ S9 bạn cần [[speed|vận tốc]] và [[distance-time-graph|đồ thị quãng đường theo thời gian]]. Từ S7 bạn cần [[trapezoid|hình thang]] và diện tích của nó, trung bình cộng của hai cạnh song song nhân với chiều cao. Từ S18 bạn cần [[natural-log|lôgarit tự nhiên]] và quy tắc lôgarit của tích @thm:logl-product. Từ S20 bạn cần [[sigma-notation|ký hiệu tổng sigma]] @def:sig-sigma, [[telescoping-sum|tổng thu gọn]] @thm:sig-telescope, tổng $1 + 2 + \dots + n$ trong @prop:gau-first-n, [[square-pyramidal-number|tổng các bình phương]] @thm:sqc-squares và tổng các lập phương @thm:sqc-cubes. Từ Chương 8 bạn cần [[limit-of-sequence-school|giới hạn của dãy số]] @def:sql-limit, các quy tắc @thm:sql-rules và định lý kẹp @thm:sql-squeeze.
