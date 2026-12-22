---
title: "BMO và bất đẳng thức John-Nirenberg"
source: content/N13-harmonic-analysis/07-bmo/index.md
source_hash: "aeb0c0ba"
translator: agent
reviewed_by: ""
---

Biến đổi Hilbert bị chặn trên $L^p(\mathbb{R})$ với $1 < p < \infty$, nhưng không bị chặn với $p = \infty$. Khối $1_{[0, 1]}$ có cận $1$, còn biến đổi $\frac1\pi \log \big| \frac{x}{x - 1} \big|$ của nó không có cận nào. Hàm $Hf$ có thể lớn đến đâu nếu $|f| \le 1$?

Lôgarit không bị chặn, nhưng theo một nghĩa khác nó gần như không đổi. Trung bình của $\log x$ trên $(0, 1)$ là $-1$, và khoảng cách trung bình tới giá trị này là $\frac2e = 0.7358$. Trên $(0, \frac18)$ trung bình giảm xuống $-3.0794$. Khoảng cách trung bình tới trung bình mới lại là $0.7358$ (@fig:hbm-opening).

::: figure fig:hbm-opening {fig=n13-hbm-opening width=0.95}
Hàm $\log x$ trên $(0, 1)$ (trái) và trên $(0, \frac18)$ (phải), với trung bình của nó trên khoảng là đường nét đứt. Diện tích phần xám giữa đồ thị và trung bình, chia cho độ dài của khoảng, là $0.7358$ trong cả hai hình.
:::

Các hàm mà khoảng cách trung bình tới trung bình của chúng có cùng một cận cho mọi hình lập phương tạo thành không gian BMO của John và Nirenberg. Chương này chứng minh rằng các tích phân kỳ dị ánh xạ các hàm bị chặn vào BMO, và rằng BMO có thể thay cho $L^\infty$ trong phép nội suy. Nó cũng chứng minh rằng một hàm của BMO không bao giờ xấu hơn một lôgarit nhiều.

## Mục tiêu

Sau chương này bạn có thể:

- tính dao độ trung bình của một hàm, và quyết định hàm đó có thuộc BMO hay không;
- chứng minh bất đẳng thức của John và Nirenberg, và dùng nó cho các chuẩn của $L^p$ với $p < \infty$;
- định nghĩa $Tf$ với một hàm bị chặn $f$ và một toán tử tích phân kỳ dị $T$, và chặn nó trong BMO;
- chặn một hàm trong $L^p$ bởi hàm cực đại sharp của nó, và nội suy giữa $L^2$ và BMO;
- quyết định một độ đo trên nửa không gian có phải là độ đo Carleson hay không, và dùng định lý nhúng;
- chia một tích thành ba phần theo tần số, và chặn tích para trên $L^2$;
- chặn giao hoán tử của một toán tử tích phân kỳ dị với một hàm của BMO, và quyết định trong các ví dụ nó có compact hay không;
- tính nửa chuẩn nhị phân của một bảng và độ lớn của các tập mức của nó.

## Kiến thức cần có

Bạn cần các hình lập phương nhị phân và hàm cực đại nhị phân (@prop:hmx-dyadic-cubes, @thm:hmx-dyadic) và nhân Poisson với cận cực đại của nó (@def:hmx-poisson, @thm:hmx-fatou). Từ Chương 4 bạn cần các toán tử Calderón-Zygmund (@def:hcz-operator), các cận của chúng (@thm:hcz-weak) và công thức với nhân (@prop:hcz-kernel-formula). Từ Chương 5 bạn cần các mảnh $\Delta_j f$ (@def:hlp-pieces). Mục 7.8 còn dùng việc các toán tử compact tạo thành một iđêan đóng (@prop:fred-ideal).

Các hàm nhận giá trị phức trừ khi có nói rõ là thực. Một hình lập phương $Q$ có các cạnh song song với các trục và có độ dài cạnh $\ell(Q)$, và $f_Q = \frac{1}{|Q|} \int_Q f \, dx$. Hình lập phương $rQ$ có cùng tâm và có cạnh dài gấp $r$ lần. Một hình lập phương có thể mở hoặc đóng, vì biên của nó là một tập có độ đo không. Chữ $C$ chỉ một hằng số có thể thay đổi từ dòng này sang dòng khác; phần văn bản nói rõ nó phụ thuộc vào những gì.
