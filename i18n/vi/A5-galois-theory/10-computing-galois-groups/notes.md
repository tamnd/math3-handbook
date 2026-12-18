---
title: Ghi chú
source: content/A5-galois-theory/10-computing-galois-groups/notes.md
source_hash: "7f837283"
translator: agent
reviewed_by: ""
---

## Lịch sử

Biệt thức của đa thức bậc hai cũng lâu đời như công thức nghiệm bậc hai, và biệt thức của đa thức bậc ba và bậc bốn ra đời cùng các công thức của Cardano và Ferrari. Lagrange dùng giải thức bậc ba của đa thức bậc bốn năm 1771, như Chương 8 đã kể. Galois nhận ra rằng một hàm của các nghiệm chỉ nhận ít giá trị dưới tác động của nhóm, chẳng hạn $\delta$ hoặc $\theta_1$, cho biết nhóm có nhỏ hay không. Các giải thức của @def:cgal-resolvent biến ý tưởng đó thành một thuật toán.

Mối liên hệ giữa số nguyên tố và nhóm đến muộn hơn. Dedekind liên hệ phân tích của $f$ modulo $p$ với các iđêan nguyên tố của trường sinh bởi một nghiệm, trong công trình về lý thuyết iđêan từ những năm 1870. Frobenius gắn với mỗi số nguyên tố một hoán vị các nghiệm năm 1880, và ông chứng minh định lý mật độ cho các phân lớp của mình (@exr:cgal-frobenius-divisions). Ông chỉ công bố bài báo năm 1896 [@frobenius1896], và ở đó ông ghi nhận rằng Dedekind đã tự tìm ra cùng hoán vị đó. Frobenius phỏng đoán dạng mạnh hơn với các lớp liên hợp. Chebotarev chứng minh nó vào đầu những năm 1920, và bản tiếng Đức xuất hiện năm 1926 [@chebotarev1926]. Artin dùng ý tưởng trong chứng minh của ông cho luật thuận nghịch của lý thuyết trường lớp.

Hilbert [@hilbert1892] chứng minh định lý bất khả quy của mình năm 1892, và nhờ nó ông tìm được các đa thức trên $\mathbb{Q}$ với nhóm $S_n$ và $A_n$ với mọi $n$. Năm 1918, Noether hỏi liệu phương pháp đa thức tổng quát có dùng được cho mọi nhóm không. Năm 1954, Shafarevich chứng minh rằng mọi nhóm giải được hữu hạn đều xuất hiện trên $\mathbb{Q}$. Trong những năm 1980, phương pháp cứng của Belyi, Fried, Matzat và Thompson thực hiện được phần lớn các nhóm đơn lẻ tẻ, trong đó có nhóm Quái vật. Nhóm Mathieu $M_{23}$ vẫn còn mở [@malle1999]. Năm 1973, Stauduhar đưa ra phương pháp đi xuống dàn nhóm con bằng các giải thức.

## Đi tiếp về đâu

Chương 11 dựng một bao đóng đại số của mọi trường. Chương 12 đặt mọi mở rộng Galois hữu hạn của $\mathbb{Q}$ vào một nhóm profinite duy nhất. Trong ngôn ngữ đó, định lý Kronecker-Weber nói rằng thương abel lớn nhất của $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ là $\varprojlim(\mathbb{Z}/n)^\times$. Trong lý thuyết số đại số, lớp Frobenius của một số nguyên tố được định nghĩa cho mọi mở rộng Galois của các trường số, thông qua các iđêan nguyên tố nằm trên $p$. Khi đó định lý Chebotarev đúng trong bối cảnh đó, và cùng với luật thuận nghịch Artin, nó là nền tảng của lý thuyết trường lớp. Mật độ trong @thm:cgal-chebotarev đến từ hàm zeta của trường và dáng điệu của nó tại $s = 1$, giống như định lý Dirichlet.

Các hệ đại số máy tính tính nhóm Galois bằng các phương pháp của chương này. Chúng phân tích modulo nhiều số nguyên tố để đoán nhóm, rồi dùng các giải thức hoặc phương pháp Stauduhar để chứng minh. Gói `galoisgroup` làm các bước đầu tiên cho đa thức bậc ba và bậc bốn. Nó tính biệt thức bằng kết thức, chọn nhánh của @alg:cgal-quartic, và đếm các mẫu modulo các số nguyên tố đầu tiên. Trong Mathlib [@mathlib2026], `Cubic.discr` là biệt thức của một đa thức bậc ba, và `Cubic.discr_eq_prod_three_roots` viết nó thành tích các bình phương của hiệu các nghiệm (@exr:cgal-lean-cubic-disc). `Polynomial.Gal` là nhóm của một đa thức, và `Polynomial.Gal.galActionHom` là tác động của nó lên các nghiệm.

## Sách khác

[@dummitfoote2004, Sections 14.6 and 14.8] tính nhóm của các đa thức bậc ba và bậc bốn bằng biệt thức và giải thức bậc ba, và phát biểu định lý Dedekind và định lý Chebotarev với các ví dụ. Serre [@serre1992, Chapter 3] chứng minh định lý bất khả quy Hilbert và đi tiếp đến phương pháp cứng. Malle và Matzat [@malle1999] trình bày chi tiết phương pháp cứng, với các bảng các nhóm đã biết là xuất hiện trên $\mathbb{Q}$. Neukirch [@neukirch1999, Chapter VII, Section 13] chứng minh định lý Chebotarev bằng các hàm zeta và các chuỗi $L$ của các trường số.
