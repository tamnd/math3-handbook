---
title: "Đẳng giống và tự đồng cấu"
source: content/T4-elliptic-curves/09-isogenies/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ánh xạ $\phi(x, y) = (x - 1/x, \ y(1 + 1/x^2))$ đưa $y^2 = x^3 - x$ tới $y^2 = x^3 + 4x$ và tôn trọng các luật nhóm. Nó gửi $T = (0, 0)$ tới $O'$, nên $P$ và $P + T$ có cùng một ảnh (@fig:isog-opening).

::: figure fig:isog-opening {fig=t4-isog-opening width=0.95}
Đẳng giống bậc 2 $\phi$ từ $E : y^2 = x^3 - x$ (bên trái) tới $E' : y^2 = x^3 + 4x$ (bên phải) trên các điểm thực. Điểm $P = (2, \sqrt6)$ trên nhánh của $E$ và điểm $P + T = (-1/2, \sqrt6/4)$ trên ô van có cùng ảnh $\phi(P) = (3/2, 5\sqrt6/4)$. Mũi tên nét đứt từ $T = (0, 0)$ đánh dấu $\phi(T) = O'$.
:::

Các Chương 4 và 6 đã tạm công nhận một số sự kiện về những ánh xạ như vậy, và chương này chứng minh phần lớn chúng. Bậc của một đẳng giống tách được đếm số phần tử của hạt nhân của nó. Các công thức Vélu dựng một đẳng giống có hạt nhân hữu hạn cho trước, và mọi đẳng giống đều có một đẳng giống đối ngẫu.

Khi có các sự kiện mà nó trích dẫn, đẳng giống đối ngẫu hoàn tất chứng minh chặn Hasse. Vành tự đồng cấu của một đường cong là $\mathbb{Z}$, hoặc một order trong một trường bậc hai ảo, hoặc một order trong một đại số quaternion. Cặp ghép Weil buộc các căn của đơn vị phải nằm trong mọi trường chứa $E[n]$.

## Mục tiêu

Sau chương này, bạn có thể:

- tính bậc, hạt nhân và tính tách được của một đẳng giống từ các công thức của nó;
- dựng đẳng giống có hạt nhân hữu hạn cho trước bằng các công thức Vélu, trên $\mathbb{Q}$ và trên $\mathbb{F}_p$;
- dùng đẳng giống đối ngẫu, và xác định $\operatorname{End}(E)$ có giao hoán hay không trong các ví dụ;
- tính cặp ghép Weil bằng các hàm Miller, và mô tả tác động Galois trên môđun Tate.

## Kiến thức cần có

Từ Chương 2 bạn cần [[weierstrass-equation|các phương trình Weierstrass]] (@def:glaw-weierstrass) và [[group-law-elliptic|luật nhóm]] (@def:glaw-group). Từ Chương 3 bạn cần [[torsion-point|các điểm xoắn]] (@def:tors-torsion-point) và [[division-polynomial|các đa thức chia]] (@def:tors-division-polynomial). Từ Chương 4 bạn cần đẳng giống bậc 2 (@prop:mord-two-isogeny). Từ Chương 6 bạn cần [[frobenius-endomorphism|tự đồng cấu Frobenius]] (@def:ecff-frobenius), [[trace-of-frobenius|vết Frobenius]] (@def:ecff-trace) và các [[supersingular-curve|đường cong eliptic siêu kỳ dị]] (@def:ecff-supersingular). Từ Chương 8 bạn cần các ánh xạ giữa các mặt xuyến (@thm:ctor-maps). Từ A5 bạn cần định lý Artin, [[inverse-limit|giới hạn ngược]] (@def:igal-inverse-limit), [[krull-topology|tôpô Krull]] (@def:igal-krull) và [[absolute-galois-group|nhóm Galois tuyệt đối]].
