---
title: Tóm tắt
source: content/F6-category-theory/09-abelian-categories/summary.md
source_hash: "153ee416"
translator: agent
reviewed_by: ""
---

- Một vật không là vật đầu và vật cuối, và nó cho một cấu xạ không $X \to 0 \to Y$ giữa hai vật bất kỳ (@def:abc-zero). Các tập có điểm gốc, các nhóm và các môđun có vật không, còn các tập thì không.
- Một phạm trù tiền cộng tính có các nhóm abel cấu xạ với phép hợp thành song tuyến tính (@def:abc-preadditive). Một song tích $A \oplus B$ thỏa mãn năm đẳng thức, và nó là một tích và một đối tích (@thm:abc-biproduct).
- Một phạm trù cộng tính là một phạm trù tiền cộng tính có vật không và có song tích (@def:abc-additive). Các cấu xạ giữa các song tích của nó là các ma trận, và phép hợp thành là phép nhân ma trận (@prop:abc-matrices).
- Một hạt nhân $\ker f$ là một cấu xạ phổ dụng $k$ với $f k = 0$, và một đối hạt nhân $\operatorname{coker} f$ là khái niệm đối ngẫu (@def:abc-kernel). Trong một phạm trù tiền cộng tính, $f$ là đơn cấu đúng khi $f g = 0$ kéo theo $g = 0$ (@prop:abc-mono-kernel).
- Một phạm trù abel là cộng tính, có hạt nhân và đối hạt nhân, và mỗi đơn cấu là một hạt nhân và mỗi toàn cấu là một đối hạt nhân (@def:abc-abelian). Một phạm trù cộng tính có hạt nhân và đối hạt nhân là abel đúng khi mỗi ánh xạ $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ là một đẳng cấu (@thm:abc-coimage-image).
- Các môđun, các nhóm abel hữu hạn và các phạm trù hàm tử vào một phạm trù abel là abel (@prop:abc-functor-category). Các nhóm abel tự do hạng hữu hạn lập thành một phạm trù cộng tính có hạt nhân và đối hạt nhân, nhưng không abel (@prop:abc-free-not-abelian).
- Một hàm tử cộng tính là khớp trái khi nó gửi mỗi dãy khớp ngắn tới một dãy khớp ở bên trái, và khớp phải khi kết quả khớp ở bên phải (@def:abc-exact-functor). Hàm tử $\operatorname{Hom}(A, -)$ là khớp trái (@thm:abc-hom-left-exact). Một liên hợp phải là khớp trái và một liên hợp trái là khớp phải (@prop:abc-adjoint-exact).
- Bổ đề năm (@thm:abc-five) và bổ đề con rắn (@thm:abc-snake) suy ra bằng các phép săn biểu đồ với các phần tử trong môđun. Bổ đề con rắn cho một ánh xạ nối $\delta \colon \ker c \to \operatorname{coker} a$ và một dãy khớp sáu số hạng.
- Định lý Freyd-Mitchell nhúng mỗi phạm trù abel nhỏ vào một phạm trù môđun bằng một hàm tử đầy đủ, trung thành và khớp (@thm:abc-freyd-mitchell). Vậy các phép săn phần tử chứng minh các bổ đề về biểu đồ trong mọi phạm trù abel.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \oplus B$ | song tích của hai vật của một phạm trù tiền cộng tính | @sec:abc-additive |
| $\ker f$ | hạt nhân của một cấu xạ $f$, một cấu xạ phổ dụng $k$ với $f k = 0$ | @sec:abc-kernels |
| $\operatorname{coker} f$ | đối hạt nhân của một cấu xạ $f$, một cấu xạ phổ dụng $c$ với $c f = 0$ | @sec:abc-kernels |
| $\operatorname{coim} f$ | đối ảnh của một cấu xạ $f$, đối hạt nhân của hạt nhân của nó | @sec:abc-abelian |
| $\operatorname{im} f$ | ảnh của một cấu xạ $f$, hạt nhân của đối hạt nhân của nó | @sec:abc-abelian |
