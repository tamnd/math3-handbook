---
title: "Hàm chắn tự tương hợp"
source: content/C17-convex-analysis/11-self-concordant-barriers/index.md
source_hash: "9010dd07"
translator: agent
reviewed_by: ""
---

[[logarithmic-barrier|Hàm chắn lôgarit]] $-\log x$ đo mỗi bước bằng khoảng cách tới vách tại $0$. Trong thước đo này, một bước có độ dài nhỏ hơn $1$ không bao giờ rời khỏi $(0, \infty)$, ma trận Hesse chỉ thay đổi trong phạm vi một thừa số bị chặn dọc theo bước đó, và độ dốc có cỡ $1$ ở mọi nơi. Chương này tìm lại ba sự kiện đó cho mỗi hàm [[self-concordant-function|tự tương hợp]] đóng và cho mỗi hàm chắn. Nhờ chúng, ta đếm được số bước của phương pháp Newton bằng một số không phụ thuộc vào hệ tọa độ. Khi đó tham số của một hàm chắn đo độ khó của một tập đối với các phương pháp bám đường của Chương 12. Các nón của các quy hoạch nón có những hàm chắn mà hàm liên hợp của chúng là hàm chắn cho các nón đối ngẫu. Ta chỉ ra rằng không hàm chắn nào của khối lập phương có tham số nhỏ hơn $n$. Phần trong của mỗi tập lồi đóng trong $\mathbb{R}^n$ có điểm trong và không chứa đường thẳng có một $(n + 1)$-hàm chắn, và hàm chắn này đến từ một biến đổi Laplace. Các chương trình nằm trong `examples/C17/barriers/`. Chúng chạy phương pháp Newton tắt dần trên các đa giác, và chúng kiểm tra các tham số và các mômen bậc ba của các ví dụ.

::: figure fig:scbr-ruler {fig=c17-scbr-ruler width=0.8}
Các khoảng của @sec:scbr-opening, $\{ y : \lVert y - x \rVert_x < 1 \} = (0, 2x)$ cho $-\log x$ tại các điểm $x = 2^k$. Mỗi khoảng nằm gọn trong $(0, \infty)$, và mỗi khoảng là quả cầu đơn vị của thước đo tại tâm của nó.
:::

## Mục tiêu

Sau chương này bạn có thể:

- so sánh các ma trận Hesse tại các điểm gần nhau bằng ellipsoid Dikin, và chặn một hàm từ trên và từ dưới bằng $\omega$ và $\omega_*$;
- đếm các bước Newton tắt dần và các bước Newton đầy đủ bằng độ giảm;
- xây dựng hàm chắn bằng quy tắc tổng và bằng các ánh xạ afin, và tìm tâm giải tích cùng hai elip của nó;
- chứng minh các đồng nhất thức của một hàm chắn thuần nhất lôgarit, và tìm hàm chắn liên hợp của một nón;
- chứng minh các cận dưới cho tham số từ các góc của một tập;
- chứng minh rằng lôgarit của biến đổi Laplace của một nón đối ngẫu là một hàm chắn với tham số $n$.

## Kiến thức cần có

Từ C4 bạn cần các hàm tự tương hợp và các quy tắc tính của chúng (@def:ipm-self-concordant, @prop:ipm-self-concordant-calculus) và các hàm chắn của nón Lorentz và nón nửa xác định (@prop:ipm-socp-barrier). Bạn cũng cần phương pháp Newton tắt dần cùng độ giảm của nó (@def:qnwt-decrement, @thm:qnwt-damped). Từ Chương 8 bạn cần các nón chính thường (@def:cprg-proper-cone), và từ Chương 1 các tập cực và định lý song cực (@def:csep-polar, @thm:csep-bipolar). Từ Chương 2 bạn cần các hàm liên hợp (@def:lcvf-conjugate). Từ N6 bạn cần các định lý hội tụ đơn điệu, Fatou, Tonelli và định lý đổi biến, cùng các tích phân phụ thuộc tham số (@thm:mct-parameter-derivative). Từ N3 bạn cần định lý hàm ngược (@thm:bder-inverse-function).

Trong chương này $Q \subseteq \mathbb{R}^n$ là một tập lồi mở khác rỗng và $\langle \cdot , \cdot \rangle$ là tích trong chuẩn. Với một hàm $\phi$ trên $Q$, ta viết $\phi'(x)$ cho gradient, $\phi''(x)$ cho ma trận Hesse và $D^3 \phi(x)$ cho đạo hàm cấp ba. Với các ma trận đối xứng, $A \preceq B$ nghĩa là $B - A$ nửa xác định dương.
