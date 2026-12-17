---
title: Ánh xạ trơn và không gian tiếp xúc
source: content/G4-manifolds/02-tangent-spaces/index.md
source_hash: "f7bd98c6"
translator: agent
reviewed_by: ""
---

Trên mặt cầu $S^2$ trong $\mathbb{R}^3$, ta có thể vẽ một mặt phẳng tiếp xúc tại mỗi điểm, như trong @fig:tgt-opening. Đó là mặt phẳng gồm vận tốc của các đường cong qua điểm đó, và N2 đã tìm ra nó là mặt phẳng trực giao với điểm đó. Trên $\mathbb{R}P^2$ ta không thể vẽ một mặt phẳng như vậy. Không có không gian nào bao quanh $\mathbb{R}P^2$ để mặt phẳng nằm trong đó, chỉ có đa tạp và các bản đồ của nó. Dù vậy, gần mỗi điểm $\mathbb{R}P^2$ trông như một mảnh của mặt phẳng, nên tại đó nó phải có một mặt phẳng tiếp xúc có số chiều $2$.

::: figure fig:tgt-opening {fig=g4-tgt-opening width=1.0}
(a) Mặt cầu $S^2$ với các mặt phẳng tiếp xúc tại ba điểm, mỗi mặt phẳng trực giao với điểm của nó. (b) Mặt phẳng xạ ảnh như một đĩa mà các điểm biên đối nhau được dán với nhau. Không thể vẽ một mặt phẳng tại các điểm của nó theo cùng cách đó, vì $\mathbb{R}P^2$ không nằm trong $\mathbb{R}^3$.
:::

Chương này định nghĩa ánh xạ trơn giữa các đa tạp, và một không gian tiếp xúc tại mỗi điểm của một đa tạp, không cần không gian bao quanh. Ý tưởng là chỉ giữ lại việc mà một vectơ tiếp xúc làm: nó lấy đạo hàm các hàm. Một vectơ tiếp xúc tại $p$ là một ánh xạ tuyến tính trên các hàm trơn tuân theo quy tắc tích tại $p$. Các ánh xạ này tạo thành một không gian vectơ $T_pM$ có số chiều $n$, và một ánh xạ trơn $F$ có một vi phân tuyến tính $dF_p$ giữa các không gian tiếp xúc. Với một mặt cầu trong $\mathbb{R}^3$, ta được lại mặt phẳng tiếp xúc cũ. Các không gian tiếp xúc ghép lại thành phân thớ tiếp xúc $TM$, một đa tạp có số chiều $2n$. Khi đó định lý hàm ngược của N2 dùng được trên đa tạp, và nó chứng minh tính bất biến của số chiều mà Chương 1 đã dùng.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra trong bản đồ xem một ánh xạ giữa các đa tạp có trơn không, và cho ví dụ về ánh xạ trơn và vi phôi trên $S^2$, $\mathbb{R}P^2$ và $SO(3)$;
- định nghĩa vectơ tiếp xúc là đạo hàm tại một điểm, và chứng minh rằng không gian tiếp xúc của một đa tạp $n$ chiều có số chiều $n$;
- tính vi phân của một ánh xạ trơn trong bản đồ, bằng quy tắc dây chuyền và quy tắc đổi tọa độ;
- tính vận tốc của một đường cong và liên hệ nó với không gian tiếp xúc của một tập mức trong N2;
- dựng phân thớ tiếp xúc và phân thớ đối tiếp xúc cùng các bản đồ của chúng;
- dùng định lý hàm ngược trên đa tạp, và chứng minh rằng $S^2 \to \mathbb{R}P^2$ là một vi phôi địa phương;
- tính vi phân và kiểm tra quy tắc tích bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần đa tạp trơn, các bản đồ và ánh xạ chuyển của chúng (@def:smf-smooth-manifold, @def:smf-transition), và các không gian thử $S^2$, $\mathbb{R}P^2$ và $SO(3)$ (@thm:smf-sphere, @thm:smf-projective, @thm:smf-so3). Từ N2, bạn cần [[total-derivative|đạo hàm toàn phần]] (@def:total-derivative), [[jacobian-matrix|ma trận Jacobi]] (@def:jacobian-matrix), [[chain-rule|quy tắc dây chuyền]] (@thm:chain-rule-rn), [[directional-derivative|đạo hàm theo hướng]] (@def:directional-derivative), [[tangent-space-level-set|không gian tiếp xúc]] của một tập mức (@def:tangent-space-level-set) và định lý hàm ngược (@thm:inverse-function). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] (@def:dual-space) và [[dual-basis|cơ sở đối ngẫu]] (@def:dual-basis).
