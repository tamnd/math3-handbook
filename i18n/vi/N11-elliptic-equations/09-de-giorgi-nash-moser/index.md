---
title: "Định lý De Giorgi-Nash-Moser"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/index.md
source_hash: "a187a9e5"
translator: agent
reviewed_by: ""
---

Trộn ngẫu nhiên các hạt của hai kim loại, ép chúng thành một tấm, và giữ hai cạnh đối diện ở hai nhiệt độ khác nhau. Độ dẫn nhiệt nhảy từ hạt này sang hạt kia. Nó không có đạo hàm, và nó cũng không liên tục. Nhiệt độ có thể trơn tới mức nào?

Mọi ước lượng của các chương vừa qua đều dùng độ trơn của các hệ số. Với tấm này, chúng không cho biết gì. Nhưng hình vẽ trông không hề hỗn loạn.

::: figure fig:edg-opening {fig=n11-edg-opening width=0.95}
(a) Một hình vuông gồm $16 \times 16$ hạt. Độ dẫn nhiệt là $1$ trong các hạt trắng và $9$ trong các hạt tô màu. (b) Các đường mức của nhiệt độ $u$, nếu $u = 0$ trên cạnh trái, $u = 1$ trên cạnh phải, và không có nhiệt chảy qua hai cạnh còn lại. Các đường có góc, nhưng không đường nào đứt, và chúng không dồn lại tại một điểm.
:::

Định lý của chương này nói rằng điều đó luôn đúng. Một nghiệm yếu của $-\operatorname{div}(A \nabla u) = 0$ liên tục Hölder, và số mũ chỉ phụ thuộc vào $n$ và vào hai hằng số eliptic. Cách sắp xếp các hạt không quan trọng, và ta không cần $A$ liên tục.

De Giorgi chứng minh điều này năm 1957. Nash chứng minh nó một cách độc lập, bằng một con đường khác, và Moser đưa ra chứng minh thứ ba năm 1960. Định lý là bước còn thiếu trong câu trả lời cho một câu hỏi của Hilbert từ năm 1900, và nó mở ra lý thuyết các phương trình phi tuyến với nhiều hơn hai biến. Chương này trình bày các chứng minh của De Giorgi và của Moser. Ta chỉ cần một bất đẳng thức cho nghiệm, bất đẳng thức Caccioppoli, nhưng ta dùng nó tại vô hạn độ cao.

## Mục tiêu

Sau chương này bạn có thể:

- tìm số mũ của một nghiệm gần một điểm kỳ dị, và giải thích vì sao nói chung không có số mũ nào tốt hơn;
- chặn một nghiệm bằng trung bình bình phương của nó nhờ phép lặp De Giorgi;
- chứng tỏ rằng dao độ của một nghiệm giảm đi với một thừa số cố định từ hình cầu này sang hình cầu tiếp theo;
- chứng minh và sử dụng bất đẳng thức Harnack cho các nghiệm dương;
- quyết định xem một nghiệm có liên tục tới biên hay không;
- chứng minh rằng các hàm cực tiểu của các năng lượng chính quy là trơn;
- tính độ dẫn nhiệt của một vật liệu được trộn ở quy mô rất nhỏ.

## Kiến thức cần có

Từ các Chương 1 và 2: phép cắt cụt (@lem:esb-truncation), giá trị biên bằng không (@prop:esb-zero-rules), các bất đẳng thức Sobolev và Poincaré (@thm:esm-sobolev, @thm:esm-poincare-wirtinger). Từ Chương 3: các hằng số $a_0$ và $a_1$ (@def:ewk-elliptic) và các phiếm hàm $f - \operatorname{div} F$ (@prop:ewk-dual). Từ Chương 4: bất đẳng thức Caccioppoli (@prop:edq-caccioppoli) và tỉ sai phân (@prop:edq-quotients). Từ Chương 5: nghiệm dưới yếu (@sec:emx-weak-solutions). Từ Chương 6, chỉ dùng cho @sec:edg-hilbert: @thm:esc-divergence và @thm:esc-higher. Từ Chương 7, chỉ dùng cho @sec:edg-harnack: @lem:ecz-exponential. Để lấy giới hạn của các dãy, ta dùng tính compact yếu (@thm:wtop-reflexive-ball), @thm:esm-rellich-kondrachov và @thm:asc-arzela-ascoli.

Trong chương này $n \ge 2$. Khi số chiều là $1$, nếu vế phải bằng $0$ thì thông lượng $A u'$ của một nghiệm là hằng số, nên $u$ là hàm Lipschitz. Ma trận $A$ thỏa mãn @eq:ewk-elliptic với các hằng số $a_0$ và $a_1$. Nó đo được, không nhất thiết đối xứng, và ta không biết gì thêm về nó. Với $p > 0$, một tập $E$ có $0 < |E| < \infty$ và một hàm đo được $v$ trên $E$, đặt
$$ m_p(v, E) = \Big( \frac{1}{|E|} \int_E |v|^p \, dx \Big)^{1/p} . $$ {#eq:edg-mean}
Theo bất đẳng thức Hölder, $m_p(v, E)$ tăng theo $p$. Các ký hiệu $\sup$ và $\inf$ chỉ cận trên đúng và cận dưới đúng cốt yếu.
