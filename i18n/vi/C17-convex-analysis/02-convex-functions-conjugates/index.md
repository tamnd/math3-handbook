---
title: "Hàm lồi và hàm liên hợp"
source: content/C17-convex-analysis/02-convex-functions-conjugates/index.md
source_hash: "d451ad06"
translator: agent
reviewed_by: ""
---

Trên không gian $\ell^2$ của các dãy số thực bình phương khả tổng, cho tọa độ thứ $n$ trọng số $n$:
$$ f(x) = \sum_{n=1}^\infty n x_n^2 , $$
với giá trị $+\infty$ khi chuỗi phân kỳ. Hàm này lồi và hữu hạn trên một tập trù mật, nhưng nó không liên tục tại bất kỳ điểm nào mà ở đó nó hữu hạn. Giá trị lớn nhất của $\langle x, y \rangle - f(x)$ là $\sum y_n^2 / (4n)$, một hàm hữu hạn và liên tục khắp nơi (@fig:lcvf-partner).

::: figure fig:lcvf-partner {fig=c17-lcvf-partner width=0.95}
(a) Các trọng số $n$ của hàm $f(x) = \sum n x_n^2$ tăng không bị chặn, nên $f$ chỉ hữu hạn trên các dãy giảm nhanh. (b) Các trọng số $1/(4n)$ của hàm liên hợp $f^*(y) = \sum y_n^2/(4n)$ không vượt quá $\frac14$, nên $f^*(y) \le \frac14 \lVert y \rVert^2$ hữu hạn khắp nơi.
:::

Vậy một hàm xấu có một bạn đồng hành tốt. Từ hàm liên hợp, ta đọc được bao nhiêu điều về hàm ban đầu? C4 trả lời câu hỏi này trên $\mathbb{R}^n$. Trong vô hạn chiều, một hàm lồi có thể hữu hạn mà không liên tục, và để có điểm cực tiểu ta cần các không gian phản xạ.

Các chương trình nằm trong `examples/C17/conjugate/`.

## Mục tiêu

Sau chương này bạn có thể:

- xác định xem một hàm nhận giá trị thực mở rộng có chính thường, lồi và nửa liên tục dưới hay không, và lập bao đóng của nó;
- chứng minh tính liên tục của một hàm lồi từ một cận trên gần một điểm, hoặc từ tính đầy đủ và tính nửa liên tục dưới;
- tính hàm liên hợp bằng các quy tắc, bằng một bảng, và theo từng điểm với một phiếm hàm tích phân, và khôi phục một hàm từ song liên hợp của nó;
- tính một tích chập infimum, một hàm khoảng cách và một bao Lipschitz qua các hàm liên hợp của chúng, và làm điều đó với dữ liệu lồi trong thời gian tuyến tính;
- đọc tính bức và sự tồn tại của một điểm cực tiểu từ hàm liên hợp;
- chuyển qua lại giữa tính lồi mạnh của một hàm và gradient Lipschitz của hàm liên hợp trên một không gian Hilbert.

## Kiến thức cần có

Từ Chương 1: các cặp đối ngẫu (@def:csep-dual-pair, @thm:csep-dual-pair), sự tách (@thm:csep-separation, @cor:csep-mazur), phần trong đại số (@def:csep-core, @thm:csep-core), hàm tựa (@prop:csep-support-function) và nón lùi xa (@prop:csep-recession, @prop:csep-recession-rn). Từ N7: các phiếm hàm đạt chuẩn (@thm:hahn-norming), định lý Mazur (@thm:wtop-mazur), tính compact yếu của hình cầu trong một không gian phản xạ (@thm:wtop-reflexive-ball) và phương pháp trực tiếp (@prop:wtop-direct-method). Cũng từ N7: phép phân tích trực giao (@thm:hilb-decomposition), định lý Lax-Milgram (@thm:hilb-lax-milgram) và đối ngẫu của các không gian $L^p$ (@thm:refl-lp-dual, @thm:refl-l1-dual). Từ N3: định lý Baire (@cor:baire-category), và từ N6: các định lý hội tụ (@thm:mct-monotone, @thm:mct-fatou).

Từ C4: trên đồ thị (@def:cvxf-epigraph), các hàm lồi mạnh và các hàm trơn (@def:cvxf-strongly-convex, @def:cvxf-l-smooth) và hàm liên hợp trên $\mathbb{R}^n$ (@def:cvxf-conjugate). Chương này chứng minh lại những gì nó cần từ các kết quả đó.
