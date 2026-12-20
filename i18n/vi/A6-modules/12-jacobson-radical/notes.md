---
title: Ghi chú
source: content/A6-modules/12-jacobson-radical/notes.md
source_hash: "6f1ca4e0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jacobson định nghĩa căn năm 1945 cho một vành bất kỳ, có hoặc không có $1$, bằng các phần tử tựa chính quy [@jacobson1945], như trong @exr:jrad-jacobson1945. Với một vành có $1$, căn này là giao của các iđêan phải tối đại, và bài báo chỉ ra rằng dạng trái và dạng phải trùng nhau. Đó là phần cuối của @thm:jrad-characterizations. Các căn trước đó là các iđêan lũy linh của đại số hoặc của vành Artin, như trong @exr:artw-wedderburn1908.

Hopkins năm 1939 [@hopkins1939] và Levitzki năm 1940 [@levitzki1940] chứng minh độc lập với nhau rằng điều kiện tối tiểu trên các iđêan một phía kéo theo điều kiện tối đại khi vành có $1$. Đó là @thm:jrad-hopkins-levitzki. @exr:jrad-hopkins1939 chỉ ra vì sao cần có $1$.

Ghi chú năm 1951 của Nakayama [@nakayama1951] phát biểu @thm:jrad-nakayama cho các vành không nhất thiết giao hoán. Ghi chú đó ghi công cho Krull và Azumaya với các dạng sớm hơn. Bài báo cùng năm của Azumaya [@azumaya1951] dùng bổ đề ở mức tổng quát này. Một số sách gọi kết quả này là bổ đề của Krull, Azumaya và Nakayama.

## Đi tiếp từ đây

A7 dùng bổ đề Nakayama trên các vành địa phương giao hoán rất thường xuyên. Bổ đề chặn số phần tử sinh, chỉ ra rằng các môđun xạ ảnh hữu hạn sinh trên một vành địa phương là tự do (@prop:jrad-local-free), và dẫn tới số chiều $\dim_k \mathfrak{m}/\mathfrak{m}^2$ của một vành địa phương. A8 nghiên cứu các đại số nhóm $k[G]$ với $\operatorname{char} k$ chia hết $|G|$. Ở đó căn khác $0$, và các môđun không phân tích được chính của @def:jrad-principal-indecomposable là các môđun xạ ảnh của lý thuyết biểu diễn modular.

Trong Mathlib [@mathlib2026], `Ring.jacobson R` là @def:jrad-jacobson-radical, được định nghĩa là `Module.jacobson R R`, giao của các iđêan trái tối đại. `Ideal.jacobson I` là giao của các iđêan trái tối đại chứa $I$, với một vành bất kỳ. `Ideal.mem_jacobson_iff` nói rằng $x \in \operatorname{jacobson}(I)$ đúng khi với mỗi $y$ có một $z$ với $zyx + z - 1 \in I$, một dạng của điều kiện 3 của @thm:jrad-characterizations. `IsNilpotent.isUnit_one_sub` là phần 1 của @prop:jrad-unit-criterion, với một vành bất kỳ. Với một vành giao hoán, `Ideal.isUnit_of_sub_one_mem_jacobson` nói rằng $r$ khả nghịch nếu $r - 1 \in J(R)$, một trường hợp của phần 2. `IsLocalRing.ringJacobson_eq_maximalIdeal` nói rằng `Ring.jacobson R` của một vành địa phương giao hoán là iđêan tối đại của nó, và `IsLocalRing.jacobson_eq_maximalIdeal` cho điều tương tự với `Ideal.jacobson I` khi $I$ là iđêan thực sự.

`Submodule.FG.eq_bot_of_le_jacobson_smul` là phần 1 của @thm:jrad-nakayama, với một vành bất kỳ; `Submodule.eq_bot_of_le_smul_of_le_jacobson` là một dạng giao hoán.

`IsArtinianRing.isNilpotent_jacobson` là @thm:jrad-artinian-nilpotent. Lớp `IsSemiprimaryRing` đòi hỏi $R/J(R)$ nửa đơn và $J(R)$ lũy linh. `IsSemiprimaryRing.isNoetherian_iff_isArtinian` nói rằng một môđun trên một vành như vậy là Noether đúng khi nó là Artin. `IsArtinianRing.tfae` bổ sung rằng, trên một vành Artin trái, điều này xảy ra đúng khi môđun hữu hạn sinh, hoặc có độ dài hữu hạn. Đó là @thm:jrad-hopkins-levitzki, và một thể hiện suy ra phần cuối, rằng $R$ là vành Noether trái. `IsArtinianRing.isSemisimpleRing_iff_jacobson` nói rằng một vành Artin trái là nửa đơn đúng khi $J(R) = 0$, phù hợp với @thm:jrad-semisimple-quotient.

Với một đồng cấu vành $f$ có hạt nhân gồm các phần tử lũy linh, `exists_isIdempotentElem_eq_of_ker_isNilpotent` nâng một lũy đẳng của ảnh, như trong @thm:jrad-lifting-idempotents. `OrthogonalIdempotents.lift_of_isNilpotent_ker` nâng một họ hữu hạn các lũy đẳng trực giao. `CompleteOrthogonalIdempotents.lift_of_isNilpotent_ker` là @prop:jrad-lift-orthogonal, và `existsUnique_isIdempotentElem_eq_of_ker_isNilpotent` là phần 1 của @exr:jrad-lift-conjugate. Chưa có trong Mathlib: @prop:jrad-minimal-generators trên các vành không nhất thiết giao hoán, phép kiểm tra vết của @prop:jrad-finite-dimensional, bước $a \mapsto 3a^2 - 2a^3$ ở đúng dạng này, và @prop:jrad-pim-simple.

## Sách khác

[@lam2001] trình bày căn trong Chương 2, với nhiều ví dụ, và việc nâng lũy đẳng trong Chương 7. [@andersonfuller1992] trình bày căn của vành và của môđun, và xây dựng lý thuyết các môđun không phân tích được chính trên các vành mà ở đó lũy đẳng nâng được.
