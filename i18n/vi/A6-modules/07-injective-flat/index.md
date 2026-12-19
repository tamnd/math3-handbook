---
title: Môđun nội xạ, môđun phẳng và địa phương hóa
source: content/A6-modules/07-injective-flat/index.md
source_hash: "1c841dc8"
translator: agent
reviewed_by: ""
---

Chương 3 đã nghiên cứu các môđun xạ ảnh $P$, là các môđun mà $\operatorname{Hom}_R(P, -)$ khớp. Chương 5 và 6 đã chỉ ra rằng $\operatorname{Hom}_R(-, N)$ và $- \otimes_R N$ mất tính khớp ở một đầu. Chương này nghiên cứu các môđun bảo toàn được tính khớp đó. Một môđun $E$ là nội xạ khi $\operatorname{Hom}_R(-, E)$ khớp, và một môđun $N$ là phẳng khi $- \otimes_R N$ khớp. Trên $\mathbb{Z}$, nhóm $\mathbb{Q}$ vừa nội xạ vừa phẳng, $\mathbb{Z}$ phẳng nhưng không nội xạ, $\mathbb{Q}/\mathbb{Z}$ nội xạ nhưng không phẳng, còn $\mathbb{Z}/6$ không có tính chất nào. Một phép thử của Baer đưa tính nội xạ về các ánh xạ đi ra từ các iđêan. Trên $\mathbb{Z}$, nó nói rằng một nhóm là nội xạ đúng khi mỗi phần tử của nó chia được cho mỗi $n \geq 1$. Các địa phương hóa $S^{-1}R$ là phẳng, và phép địa phương hóa cho phép ta nghiên cứu một môđun theo từng số nguyên tố một. @fig:injf-opening minh họa tính chất định nghĩa các môđun nội xạ.

::: figure fig:injf-opening {fig=a6-injf-opening width=0.95}
Mở rộng các ánh xạ vào một môđun. (a) $E$ là nội xạ khi, với mỗi ánh xạ đơn ánh $i: A \to B$, mỗi ánh xạ $f: A \to E$ mở rộng được thành một ánh xạ $g: B \to E$ với $gi = f$. (b) Phép bao hàm $2\mathbb{Z} \subset \mathbb{Z}$ và ánh xạ $f$ với $f(2) = 1$. Vào $\mathbb{Q}$, $f$ mở rộng được bởi $g(1) = 1/2$. Vào $\mathbb{Z}$, nó không mở rộng được, vì không có số nguyên $g(1)$ nào thỏa $2g(1) = 1$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một môđun có nội xạ hay không, bằng tính chất mở rộng, tiêu chuẩn Baer và, trên một miền iđêan chính, tính chia được;
- tính toán trong $\mathbb{Q}/\mathbb{Z}$ và trong các nhóm Prüfer $\mathbb{Z}(p^\infty)$, và đặt mỗi môđun vào bên trong một môđun nội xạ;
- xác định một môđun có phẳng hay không, và dùng sự kiện rằng trên một miền iđêan chính, phẳng nghĩa là không xoắn;
- dựng địa phương hóa $S^{-1}M$, tính các địa phương hóa của một nhóm abel hữu hạn, và đồng nhất $S^{-1}M$ với $S^{-1}R \otimes_R M$;
- chỉ ra rằng một môđun bằng không, hoặc một ánh xạ là đơn ánh hay toàn ánh, bằng cách kiểm tra tại mỗi iđêan tối đại.

## Kiến thức cần có

Từ Chương 6, bạn cần tính khớp trái của Hom và phép liên hợp tensor-Hom (@thm:hadj-left-exact, @thm:hadj-adjunction). Từ Chương 5, bạn cần [[tensor-product-modules|tích tensor của các môđun]] và các quy tắc của nó (@def:tnsm-tensor-product, @thm:tnsm-universal, @prop:tnsm-unit, @prop:tnsm-direct-sums, @thm:tnsm-right-exact). Từ Chương 3, bạn cần [[projective-module|môđun xạ ảnh]] (@def:proj-projective, @thm:proj-equivalent), và từ Chương 2 là [[short-exact-sequence|dãy khớp ngắn]] (@ex:exsq-two). Từ A4, bạn cần [[multiplicative-set|tập nhân]] và [[ring-of-fractions|vành các thương]] (@def:idom-multiplicative-set, @def:idom-ring-of-fractions, @prop:idom-local), [[torsion-element|phần tử xoắn]] (@def:modh-torsion), [[maximal-ideal|iđêan tối đại]] (@prop:rquo-maximal-exists), hạng tử trực tiếp (@prop:modh-summand), cùng @prop:snf-crt-split và @cor:snf-torsion-free. Từ A2, bạn cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn).
