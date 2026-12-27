---
title: "Bó mạch lạc và định lý Oka"
source: content/N15-several-complex-variables/09-coherent-sheaves/index.md
source_hash: "1dd6a677"
translator: agent
reviewed_by: ""
---

Ta lấy các hàm $z$ và $w$ trên $\mathbb{C}^2$ và tìm mọi cặp $(a, b)$ các hàm chỉnh hình với $az + bw = 0$. Một cặp như vậy là $(w, -z)$, và mỗi cặp khác là một bội của cặp này. Điều này đúng ở gần $0$, và cũng đúng ở gần mỗi điểm khác, với cùng cặp đó. Ở bên trái của @fig:ochr-relations, cặp này được vẽ như một mũi tên tại các điểm thực.

::: figure fig:ochr-relations {fig=n15-ochr-relations width=1.0 panels=2}
Bên trái: quan hệ $(w, -z)$ của các hàm $z$ và $w$ tại các điểm thực. Bên phải: một hàm trơn $\varphi$ trên $\mathbb{R}$ bằng $0$ với $x \le 0$, và một hàm $\psi$ với $\psi\varphi = 0$.
:::

Ở bên phải, các hàm là các hàm trơn trên $\mathbb{R}$. Một hàm $\psi$ với $\psi\varphi = 0$ phải bằng $0$ ở những nơi mà $\varphi$ khác $0$. Ở gần $0$ có rất nhiều hàm $\psi$ như vậy, và không danh sách hữu hạn nào gồm các hàm này sinh ra được các hàm còn lại.

Với các hàm chỉnh hình tại một điểm, đại số cho ta một danh sách hữu hạn, vì vành $\mathcal{O}_n$ là vành Noether. Nhưng một hàm được xác định trên một tập mở. Danh sách dùng được tại điểm $0$ có dùng được tại mỗi điểm ở gần không? Oka chứng minh rằng câu trả lời là “có”. Khẳng định này nối các điểm với nhau, và phần còn lại của chương dùng nó nhiều lần.

Một bó có các danh sách hữu hạn như vậy, cho các phần tử sinh và cho các quan hệ, được gọi là bó mạch lạc. Ta chỉ ra rằng các hạt nhân, các thương và các ảnh trực tiếp qua ánh xạ hữu hạn vẫn mạch lạc. Ta chứng minh định lý Cartan về các hàm bằng $0$ trên một tập giải tích. Nhờ định lý này, ta tìm các điểm kỳ dị của một tập bằng các phương trình, định nghĩa các không gian phức, và đếm các điểm của một thớ kể cả bội.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem một bó các môđun có kiểu hữu hạn hay không, và có mạch lạc hay không;
- chứng minh định lý Oka, và tìm các quan hệ của các hàm đã cho ở gần mọi điểm của một lân cận;
- chỉ ra rằng một bó là mạch lạc nhờ một dãy khớp có hai bó mạch lạc;
- tìm giá của một bó mạch lạc và các điểm mà tại đó bó này tự do địa phương;
- chứng minh rằng bó iđêan của một tập giải tích là mạch lạc, và mô tả các điểm kỳ dị bằng các phương trình;
- tính ảnh trực tiếp qua một ánh xạ hữu hạn và số điểm của các thớ kể cả bội;
- viết một giải thức tự do của một môđun các mầm.

## Kiến thức cần có

Chương 1: @prop:hsev-equations, @thm:hsev-inverse, @thm:hsev-identity.

Chương 7: @lem:wprp-regular, @lem:wprp-good, @thm:wprp-preparation, @thm:wprp-division, @cor:wprp-polynomial-quotient, @thm:wprp-noetherian, @prop:wprp-free, @thm:wprp-puiseux.

Chương 8: @def:aset-analytic, @lem:aset-identity, @thm:aset-hypersurface, @ex:aset-umbrella, @thm:aset-parametrization, @thm:aset-nullstellensatz, @thm:aset-dimension, @cor:aset-dimension, @thm:aset-riemann, @def:aset-finite, @thm:aset-finite.

F6: @def:shv-sheaf, @def:shv-stalk, @thm:shv-abelian, @prop:shv-exponential, @def:shv-images. A4: @prop:noeth-pid, @prop:noeth-fg-module, @thm:snf-smith. A6: @thm:jrad-nakayama, @cor:jrad-lift-generators. A7: @thm:acmp-krull-intersection.

A10: @thm:exto-tor-balance và @thm:exto-koszul-regular, chỉ dùng cho @sec:ochr-syzygies, và @def:drvf-sheaf-cohomology cho @sec:ochr-grauert. G4: @prop:tgt-hadamard, dùng cho một ví dụ.

Trong chương này $n \ge 0$, và $\Omega$ là một tập mở trong $\mathbb{C}^n$. Một *đa tạp phức* có số chiều $n$ là một không gian Hausdorff với các bản đồ vào các tập mở của $\mathbb{C}^n$ mà các phép chuyển bản đồ là song chỉnh hình. Các hàm chỉnh hình, các tập giải tích và các mầm trên đa tạp được định nghĩa bằng các bản đồ. Mọi câu hỏi của ta đều có tính địa phương, nên bạn có thể hiểu $X$ là một tập mở trong $\mathbb{C}^n$. Ta viết $\mathcal{O}$ hoặc $\mathcal{O}_X$ cho bó các hàm chỉnh hình trên $X$. Thớ $\mathcal{O}_{X, x}$ của bó này đẳng cấu với $\mathcal{O}_n$, và có iđêan tối đại $\mathfrak{m}_x$. Cụm từ “ở gần $x$” có nghĩa là “trên một lân cận mở nào đó của $x$”.

Các chương trình nằm ở `examples/N15/syzygies/`.
