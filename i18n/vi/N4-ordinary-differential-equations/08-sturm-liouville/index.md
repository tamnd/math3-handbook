---
title: "Lý thuyết Sturm-Liouville và dao động"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/index.md
source_hash: "ba05b5a0"
translator: agent
reviewed_by: ""
---

Một sợi dây có hai đầu cố định, một đầu nặng hơn đầu kia. Các mode dao động của nó không còn là các đường hình sin của Chương 7, và nói chung không có công thức nào cho chúng. Dù vậy, @fig:strm-opening cho thấy chúng trông giống các đường hình sin: mode thứ nhất không có không điểm nào bên trong khoảng, mode thứ hai có một, mode thứ ba có hai và mode thứ tư có ba. Các không điểm dịch về phía đầu nặng, nhưng số lượng của chúng không đổi. Chương này chứng minh rằng cách đếm này đúng với mọi phương trình dạng $-(p y')' + q y = \lambda w y$ với các điều kiện tách, và nó tìm các trị riêng mà không cần giải phương trình.

::: figure fig:strm-opening {fig=n4-strm-opening width=1.0}
Bốn mode đầu tiên của một sợi dây trên $[0, 1]$ với hai đầu cố định và mật độ $w(t) = 1/(1 + t)^2$, tức là các hàm riêng của $-y'' = \lambda w y$ với $y(0) = y(1) = 0$, mỗi hàm được chuẩn hóa để giá trị lớn nhất bằng $1$. Mode thứ $k$ là $\sqrt{1 + t} \, \sin\big( k\pi \ln(1 + t) / \ln 2 \big)$ và có $k - 1$ không điểm bên trong khoảng, tại các điểm $2^{j/k} - 1$ (các chấm). Đầu bên trái nặng hơn kéo các không điểm sang trái.
:::

Chương 7 đã xét $-y'' = \lambda y$, ở đó các hàm riêng là $\sin n\pi t$ và mọi câu hỏi đều có câu trả lời tường minh. Ở đây các hệ số $p$, $q$ và trọng $w$ là các hàm. Công cụ là của Charles Sturm và Joseph Liouville từ năm 1836. Đồng nhất thức Lagrange làm cho bài toán đối xứng với một tích trong có trọng $w$, nên các trị riêng là số thực và các hàm riêng trực giao. Các định lý của Sturm so sánh các không điểm của nghiệm của hai phương trình mà không cần giải phương trình nào. Góc Prüfer viết một nghiệm ở dạng cực và biến việc đếm không điểm thành sự tăng của một góc, góc này tăng theo $\lambda$. Từ góc đó ta có tất cả các trị riêng cùng một lúc: một dãy tăng $\lambda_1 < \lambda_2 < \cdots$ dần tới vô cùng, với $k - 1$ không điểm cho hàm riêng thứ $k$. Khi đó hàm Green của Chương 7 cho một toán tử đối xứng compact, và các hàm riêng của nó là đầy đủ: mỗi hàm liên tục có một khai triển theo chúng. Trị riêng nhỏ nhất là giá trị nhỏ nhất của một thương Rayleigh, như với một ma trận đối xứng trong A1.

## Mục tiêu

Sau chương này bạn có thể:

- viết một phương trình tuyến tính cấp hai ở dạng Sturm-Liouville và nêu khi nào bài toán là chính quy;
- chứng minh đồng nhất thức Lagrange, và suy ra rằng các trị riêng là số thực và đơn, và các hàm riêng trực giao với trọng $w$;
- chứng minh các định lý tách và so sánh của Sturm và dùng chúng để chặn khoảng cách giữa các không điểm;
- lập phương trình của góc Prüfer, chứng minh rằng góc này tăng theo $\lambda$, và dùng nó để chứng minh định lý dao động;
- tính các trị riêng bằng phương pháp bắn trên góc Prüfer, và ước lượng chúng bằng định luật Weyl;
- khai triển một hàm theo các hàm riêng, với sự hội tụ trung bình và, với các hàm trơn, sự hội tụ đều;
- chặn trên và chặn dưới trị riêng thứ nhất bằng thương Rayleigh.

## Kiến thức cần có

Từ Chương 7, bạn cần hàm Green (@thm:bvp-green), tính đối xứng của nó (@prop:bvp-green-symmetric) và các trị riêng của $-y'' = \lambda y$ (@prop:bvp-dirichlet-eigen). Từ Chương 5, bạn cần định thức Wronski (@def:lvar-wronskian) và công thức Abel (@thm:lvar-abel), và từ Chương 4 đạo hàm của một nghiệm theo một tham số (@thm:dep-differentiable). Từ N3, bạn cần sự kiện các toán tử tích phân là compact (@thm:asc-integral-operator). Từ A1, bạn cần định lý phổ cho ma trận đối xứng (@thm:spectral-real) và thương Rayleigh (@thm:rayleigh).
