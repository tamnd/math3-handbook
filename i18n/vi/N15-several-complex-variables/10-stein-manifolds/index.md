---
title: "Đa tạp Stein và các định lý A và B của Cartan"
source: content/N15-several-complex-variables/10-stein-manifolds/index.md
source_hash: "2d180669"
translator: agent
reviewed_by: ""
---

Lấy vỏ cầu $1 \le |x| \le 2$ trong $\mathbb{C}^2$ và dán mỗi điểm $x$ của mặt cầu trong với điểm $2x$ của mặt cầu ngoài, như trong @fig:stei-hopf. Kết quả $X$ không có biên, và ở gần mỗi điểm, $X$ trông giống một tập mở trong $\mathbb{C}^2$. Vậy lý thuyết địa phương của ba chương trước đúng trên $X$.

::: figure fig:stei-hopf {fig=n15-stei-hopf width=0.75}
Một vỏ cầu trong $\mathbb{C}^2$, vẽ trong mặt phẳng gồm các điểm $(z, w)$ có $z$ và $w$ thực. Các mũi tên đưa mặt cầu trong đến mặt cầu ngoài bằng ánh xạ $x \mapsto 2x$. Mỗi quỹ đạo của ánh xạ này có một điểm trong vỏ cầu, hoặc hai điểm trên biên của vỏ cầu.
:::

Những hàm nào chỉnh hình trên $X$? Chỉ có các hằng số: $X$ compact, và nguyên lý cực đại loại trừ mọi hàm khác. Không có hàm toàn cục nào tách hai điểm của $X$, và không có hàm toàn cục nào cho ta một tọa độ tại một điểm. Trên $X$, lý thuyết địa phương không bao giờ trở thành toàn cục.

Đường cong $\{zw = 1\}$ trong $\mathbb{C}^2$ là trường hợp ngược lại hoàn toàn. Mọi đa thức theo $z$ và $w$ đều là hàm trên đường cong này. Ta sẽ thấy rằng mỗi hàm chỉnh hình trên đường cong thác triển được lên $\mathbb{C}^2$, và mỗi bài toán thuộc một loại nhất định, nếu giải được ở gần mỗi điểm, thì giải được trên cả đường cong.

Một đa tạp phải có gì để các nghiệm địa phương ghép được thành một nghiệm toàn cục? Karl Stein đã đưa ra các điều kiện, và từ các điều kiện đó Cartan và Serre đã chứng minh hai định lý. Định lý A nói rằng có đủ nhiều lát cắt toàn cục. Định lý B nói rằng trở ngại đối với việc ghép, một nhóm đối đồng điều, bằng $0$. Trong chương này ta chứng minh cả hai định lý, trước hết trên các hộp trong $\mathbb{C}^m$, rồi trên mỗi đa tạp Stein.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định với nhiều đa tạp xem chúng có phải là đa tạp Stein hay không;
- tính đối đồng điều của bó $\mathcal{O}$ bằng $\bar\partial$, và bằng chuỗi Laurent trên một phủ;
- tách một ma trận chỉnh hình khả nghịch thành hai nhân tử, mỗi nhân tử ứng với một trong hai hộp;
- chứng minh các định lý A và B, trước hết trên các hộp, rồi trên các đa tạp Stein;
- thác triển các hàm từ một tập giải tích, chia cho các hàm không có không điểm chung, và giải bài toán Cousin thứ hai khi tôpô cho phép.

## Kiến thức cần có

Chương 1: @def:hsev-submanifold, @prop:hsev-dbar, @prop:hsev-equations, @thm:hsev-identity, @thm:hsev-inverse, @thm:hsev-maximum, @thm:hsev-poincare. Chương 2: @cor:hart-isolated, @cor:hart-polydisc, @thm:hart-laurent.

Chương 3: @def:dhol-hull, @prop:dhol-hull, @thm:dhol-cartan-thullen. Chương 4: @thm:plsh-holomorphy. Chương 5: @cor:dbar-local, @lem:dbar-weyl.

Chương 7: @thm:wprp-closure. Chương 8: @def:aset-analytic. Chương 9: @lem:ochr-near, @cor:ochr-calculus, @thm:ochr-cartan, @lem:ochr-quotient, @def:ochr-space.

Từ A10, về đối đồng điều của bó: @thm:drvf-flasque, @thm:drvf-acyclic, @thm:drvf-mayer-vietoris, @thm:drvf-milnor, @thm:drvf-lim, @prop:drvf-mittag-leffler, @prop:drvf-closed, @prop:drvf-locally-zero, @prop:lexh-filtered, @thm:chcx-five, @cor:grss-leray-cover, @prop:grss-cech-h1. Từ A6: @cor:jrad-lift-generators.

Từ G4: @thm:pou-partition-exists, @lem:pou-compact-exhaustion, @thm:stk-stokes, @lem:drc-homotopy-formula.

Một hàm chỉnh hình *ở gần* một tập $K$ nếu hàm này chỉnh hình trên một tập mở nào đó chứa $K$. Mọi bó đều là bó các nhóm abel. Ký hiệu $H^q(X, \mathcal{F})$ là đối đồng điều của bó $\mathcal{F}$ trên $X$, và $\mathcal{O}$ là bó các hàm chỉnh hình trên $X$.

Các chương trình nằm ở `examples/N15/cartan-lemma/`.
