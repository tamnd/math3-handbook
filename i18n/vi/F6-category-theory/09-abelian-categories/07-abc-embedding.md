---
title: Định lý nhúng
source: content/F6-category-theory/09-abelian-categories/07-abc-embedding.md
source_hash: "5f7e70aa"
translator: agent
reviewed_by: ""
---

Mục này phát biểu định lý nhúng Freyd-Mitchell: mỗi phạm trù abel nhỏ là một phạm trù con đầy của một phạm trù môđun, qua một hàm tử khớp. Nhờ nó, các phép săn của @sec:abc-chase chứng minh bổ đề năm và bổ đề con rắn trong mọi phạm trù abel. Sau đó một mục liên kết chỉ tới A6, nơi các bổ đề này và tính khớp của tensor và Hom quay lại với môđun.

## Định lý

Các chứng minh của @sec:abc-chase dùng các phần tử của môđun. Một phạm trù abel $\mathcal{A}$ không có phần tử, nhưng nó có thể có một hàm tử khớp tới môđun không làm mất thông tin. Định lý nói rằng một hàm tử như vậy tồn tại khi các vật của $\mathcal{A}$ tạo thành một tập.

::: theorem thm:abc-freyd-mitchell (Định lý nhúng Freyd-Mitchell)
Cho $\mathcal{A}$ là một phạm trù abel nhỏ. Khi đó có một vành $R$ và một hàm tử khớp [[fully-faithful-functor|đầy đủ và trung thành]] $F \colon \mathcal{A} \to \mathsf{Mod}_R$.
:::

::: lean thm:abc-freyd-mitchell
:::

Ta phát biểu định lý mà không chứng minh. **Định lý nhúng Freyd-Mitchell** cần nhiều công cụ hơn những gì chương này có. Một chứng minh nhúng $\mathcal{A}$ vào phạm trù đối $\mathcal{D}^{\mathrm{op}}$ của một phạm trù abel $\mathcal{D}$ có các tổng vô hạn và có một vật nội xạ $E$ phát hiện được các cấu xạ khác không. Khi đó $F$ là một hàm tử Hom $\operatorname{Hom}(G, -)$ trên $\mathcal{D}^{\mathrm{op}}$, trong đó $G$ là một tích các bản sao của $E$ trong $\mathcal{D}$, và $R$ đến từ vành các tự đồng cấu của $G$. Ba ví dụ sau cho thấy định lý khẳng định điều gì.

1. *Nhóm abel hữu hạn.* Phép bao hàm các nhóm abel hữu hạn vào $\mathsf{Ab} = \mathsf{Mod}_{\mathbb{Z}}$ là đầy đủ và trung thành và khớp, vì hạt nhân và đối hạt nhân của các nhóm hữu hạn là hữu hạn.
2. *Môđun hữu hạn sinh.* Với một vành Noether $R$, một môđun con của một môđun hữu hạn sinh là hữu hạn sinh. Vậy các môđun hữu hạn sinh tạo thành một phạm trù con đầy abel của $\mathsf{Mod}_R$, và phép bao hàm là khớp.
3. *Biểu diễn.* Với một nhóm $G$, các hàm tử $\mathsf{B}G \to \mathsf{Ab}$ là các môđun trên vành nhóm $\mathbb{Z}[G]$, và $[\mathsf{B}G, \mathsf{Ab}]$ tương đương với $\mathsf{Mod}_{\mathbb{Z}[G]}$. Một tương đương thì đầy đủ và trung thành và khớp. Ở đây phạm trù không nhỏ, nhưng kết luận vẫn đúng.

## Định lý mang lại gì

Một hàm tử khớp [[faithful-functor|trung thành]] $F \colon \mathcal{A} \to \mathcal{B}$ giữa các phạm trù abel phản ánh vật không. Nếu $F(X) = 0$, thì $F(1_X) = 0 = F(0)$, nên $1_X = 0$ và $X$ là một vật không. Nó cũng phản ánh tính khớp. Cho $F(A) \to F(B) \to F(C)$ là khớp. Khi đó $F(g f) = F(g) F(f) = 0$, nên $g f = 0$ nhờ tính trung thành. Mức độ không khớp tại $B$ được đo bởi đối hạt nhân $H$ của ánh xạ $\operatorname{im} f \to \ker g$. Một hàm tử khớp bảo toàn hạt nhân, đối hạt nhân và ảnh, nên $F(H)$ chính là vật tương ứng của dãy $F(A) \to F(B) \to F(C)$. Vật này là $0$, nên $H = 0$, và $A \to B \to C$ là khớp. Theo cùng cách đó, $F$ phản ánh đơn cấu và toàn cấu.

Bây giờ cho $\mathcal{A}$ là một phạm trù abel bất kỳ, và lấy một biểu đồ trong $\mathcal{A}$ có hữu hạn vật và cấu xạ. @exr:abc-mitchell chỉ ra rằng biểu đồ nằm trong một phạm trù con đầy nhỏ $\mathcal{A}_0$, là abel và có các hạt nhân, đối hạt nhân và song tích của $\mathcal{A}$. Áp dụng @thm:abc-freyd-mitchell cho $\mathcal{A}_0$. Biểu đồ được gửi thành một biểu đồ môđun có cùng các hàng khớp và cùng các hình vuông giao hoán. Với bổ đề năm, phép săn cho thấy $F(a_3)$ là một đẳng cấu, nên $a_3$ là đơn cấu và toàn cấu, và là một đẳng cấu. Với bổ đề con rắn, ánh xạ nối $\delta$ của môđun là một cấu xạ $F(\ker c) \to F(\operatorname{coker} a)$. Vì $F$ đầy, nó bằng $F(\delta)$ với một cấu xạ $\delta$ của $\mathcal{A}_0$, và dãy sáu số hạng là khớp trong $\mathcal{A}$ vì $F$ phản ánh tính khớp. Vậy:

1. @thm:abc-five và @thm:abc-snake đúng trong mọi phạm trù abel.
2. @lem:abc-three-by-three đúng trong mọi phạm trù abel.
3. Mỗi mệnh đề về một biểu đồ hữu hạn mà định lý chứng minh cho môđun, phát biểu bằng tính khớp, các hình vuông giao hoán, đơn cấu và toàn cấu, đều đúng trong mọi phạm trù abel.

Định lý không chuyển được các mệnh đề về tổng hay tích vô hạn. Một phạm trù bó là abel, nhưng tích vô hạn của các bó không nhất thiết khớp, trong khi tích của các môđun là khớp. Các tiên đề AB3 đến AB5 của Grothendieck (@exr:abc-grothendieck) phân loại các phạm trù abel theo những tính chất như vậy.

## Môđun, tensor và đại số đồng điều {#sec:abc-link-a6 link=A6}

Mục này nối chương với A6, và phần còn lại của sách không phụ thuộc vào nó. A6 chứng minh [[five-lemma|bổ đề năm]] (@thm:exsq-five) và bổ đề năm ngắn (@prop:exsq-short-five) cho môđun, và [[snake-lemma|bổ đề con rắn]] (@thm:exsq-snake) cùng đồng cấu nối của nó. Đây là các trường hợp môđun của @thm:abc-five và @thm:abc-snake. A6 cũng chứng minh rằng tích tensor của các môđun là khớp phải (@thm:tnsm-right-exact, trong @sec:tnsm-right-exact) và Hom là khớp trái (@thm:hadj-left-exact, trong @sec:hadj-left-exact). @prop:abc-adjoint-exact suy ra cả hai từ phép liên hợp tensor-Hom của môđun.

Một môđun $P$ là xạ ảnh khi $\operatorname{Hom}(P, -)$ khớp (@def:proj-projective), và một môđun $I$ là nội xạ khi $\operatorname{Hom}(-, I)$ khớp (@def:injf-injective). Các định nghĩa này có nghĩa trong mọi phạm trù abel. A10 (Đại số đồng điều) xây dựng các hàm tử dẫn xuất của một hàm tử khớp trái hoặc khớp phải từ các giải thức xạ ảnh và nội xạ. Các hàm tử dẫn xuất của $\operatorname{Hom}$ và $\otimes$ đo xem các hàm tử này cách tính khớp bao xa.

::: check chk:abc-embedding
1. Vì sao một hàm tử khớp trung thành gửi một vật khác không thành một vật khác không?
2. Hàm tử $\mathsf{Ab} \to \mathsf{Ab}$, $A \mapsto A \oplus A$, là trung thành và khớp. Nó có đầy không?
3. Trong chứng minh bổ đề con rắn trong $\mathcal{A}$, tính đầy của $F$ được dùng ở đâu?
:::
