---
title: "Lấy mẫu nén"
source: content/C6-signal-processing/10-compressed-sensing/index.md
source_hash: "edaf8fc4"
translator: agent
reviewed_by: ""
---

Một máy chụp cộng hưởng từ không chụp cơ thể như một máy ảnh. Nó đo các số của biến đổi Fourier của bức ảnh, lần lượt theo từng đường thẳng trong mặt phẳng tần số. Mỗi đường cần thời gian, và bệnh nhân không được cử động. Vì vậy ta muốn đo ít đường hơn.

@fig:cpsr-scan cho thấy điều có thể xảy ra. Bức ảnh là hình mẫu của @sec:imgp-radon với $128 \times 128$ giá trị. Ta giữ biến đổi Fourier rời rạc của nó trên $16$ đường thẳng qua gốc tọa độ, tức một phần tám số hệ số. Nếu ta đặt $0$ cho các hệ số còn thiếu rồi biến đổi ngược, sai số tương đối là $38$ phần trăm, và bức ảnh đầy các vệt. Bức ảnh cuối dùng cùng dữ liệu đó. Trong mọi bức ảnh có dữ liệu này, nó có biến phân toàn phần nhỏ nhất, và sai số tương đối của nó là $1.8$ phần trăm. Với $17$ đường, cùng phương pháp ấy trả lại hình mẫu, chỉ sai khác các sai số làm tròn.

::: figure fig:cpsr-scan {fig=c6-cpsr-scan width=1}
Từ trái sang phải: hình mẫu, $16$ đường gồm các tần số được đo với gốc tọa độ ở giữa, và hai bức ảnh từ dữ liệu này. Bức thứ nhất có $0$ ở các hệ số còn thiếu, và bức thứ hai có biến phân toàn phần nhỏ nhất.
:::

Một máy ảnh ghi hàng triệu con số rồi bỏ đi phần lớn, vì bức ảnh thưa trong một cơ sở tốt. Chương 9 đã giải thích vì sao ít hệ số đến thế là đủ. Chương này hỏi liệu ngay từ đầu ta có thể chỉ đo một ít con số hay không.

Khó khăn là ta không biết trước những hệ số nào sẽ lớn. Một phép đo tuyến tính lấy $m$ số từ một vectơ có độ dài $N > m$ làm mất thông tin, và có vô số vectơ cho cùng dữ liệu. Nhưng phần lớn chúng không thưa. Ta sẽ thấy rằng một ma trận ngẫu nhiên có khoảng $k \log \frac Nk$ hàng phân biệt được mọi vectơ $k$-thưa, và một quy hoạch tuyến tính tìm ra vectơ đúng.

Cột mốc của cuốn sách là @thm:cpsr-exact-recovery. Định lý nói rằng theo đuổi cơ sở khôi phục mọi vectơ $k$-thưa nếu ma trận gần như giữ nguyên độ dài của mọi vectơ $2k$-thưa.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định từ không gian null của một ma trận xem theo đuổi cơ sở có khôi phục mọi vectơ $k$-thưa hay không;
- tính các hằng số đẳng cự của những ma trận nhỏ, và chặn chúng bằng độ kết hợp;
- chứng minh rằng một hằng số đẳng cự nhỏ cho sự khôi phục chính xác, và cho sự khôi phục ổn định từ dữ liệu có nhiễu;
- chứng minh rằng một ma trận ngẫu nhiên có hằng số đẳng cự nhỏ khi nó có đủ nhiều hàng;
- nói được theo đuổi cơ sở cần ít nhất bao nhiêu phép đo;
- thực hiện phương pháp Prony, và giải thích vì sao nó thất bại khi dữ liệu có sai số;
- viết chương trình cho theo đuổi cơ sở bằng phép tách và cho phép lấy ngưỡng cứng lặp.

## Kiến thức cần có

Bạn cần Chương 9: vectơ thưa (@def:sprs-sparse), độ kết hợp (@def:sprs-coherence), theo đuổi cơ sở (@def:sprs-basis-pursuit) và chứng minh của @thm:sprs-basis-pursuit. Từ P1 bạn cần cận Chernoff (@thm:chernoff-bound), cận hợp (@thm:union-bound) và hàm sinh mômen (@def:mgf). Từ N3 bạn cần các lưới (@def:cpt-epsilon-net), và từ A1 định lý phổ (@thm:spectral-real). @sec:cpsr-lower dùng các phương trình sai phân của @sec:ztrf-difference và ma trận Vandermonde (@def:itp-vandermonde). @sec:cpsr-stable nhắc đến lasso (@def:prox-lasso). @sec:cpsr-algorithms dùng ADMM (@def:prox-admm), và biến phân toàn phần (@def:imgp-total-variation). Một bài tập dùng bất đẳng thức Hoeffding (@thm:hoeffding).

Ký hiệu là ký hiệu của Chương 9. $\mathbb{K}$ là $\mathbb{R}$ hoặc $\mathbb{C}$, tích vô hướng $\langle u, v \rangle = \sum_i \overline{u_i} v_i$ tuyến tính liên hợp theo $u$, và $\lVert x \rVert$ là chuẩn Euclid. $A$ là một ma trận $m \times N$. Với một tập chỉ số $S$, trong chương này $h_S$ là vectơ có độ dài $N$ trùng với $h$ trên $S$ và bằng $0$ ở các chỗ khác, và $S^c$ là tập các chỉ số còn lại.
