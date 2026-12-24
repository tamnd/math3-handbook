---
title: "Gödel đã chứng minh điều gì"
source: content/F9-forcing/03-choice-gch-in-l/05-gchl-consistency.md
source_hash: "03527f1a"
translator: agent
reviewed_by: ""
---

Giả thuyết continuum có đúng không? Mục trước không khẳng định như vậy. Mục đó nói rằng CH đúng trong một thế giới, và thế giới này có thể nhỏ hơn thế giới của ta. Nhưng một phần của câu hỏi nay đã được quyết định vĩnh viễn. Sẽ không ai tìm được một chứng minh bác bỏ CH từ các tiên đề của ZFC, trừ khi chính ZF có một mâu thuẫn.

## Chuyển đổi các chứng minh

::: theorem thm:gchl-consistency (Gödel: tính phi mâu thuẫn tương đối của AC và GCH)
Nếu ZF phi mâu thuẫn thì ZFC với GCH phi mâu thuẫn. Lý thuyết này vẫn phi mâu thuẫn nếu ta thêm tiên đề $\mathbf{V} = \mathbf{L}$.
:::

::: proof
Cho $S$ là lý thuyết ZF với tiên đề $\mathbf{V} = \mathbf{L}$. Theo @thm:gchl-choice và @thm:gchl-gch, $S$ chứng minh tiên đề chọn và GCH. Vậy mỗi định lý của ZFC với GCH và $\mathbf{V} = \mathbf{L}$ là một định lý của $S$. Theo @cor:cstr-v-equals-l, một mâu thuẫn trong $S$ cho một mâu thuẫn trong ZF. Vậy nếu ZF phi mâu thuẫn thì $S$ phi mâu thuẫn, và ZFC với GCH cùng mọi phần của $S$ cũng phi mâu thuẫn.
:::

Giả thiết là tính phi mâu thuẫn của ZF, không phải của ZFC. Nói riêng, *tiên đề chọn không thêm một mâu thuẫn nào vào ZF*. Nếu bạn tin ZF thì bạn có thể tin ZFC và GCH.

Định lý này là một phát biểu về các văn bản hữu hạn. Giả sử có người đưa cho ta một chứng minh của $0 = 1$ từ các tiên đề của ZFC và GCH. Khi đó ta có thể thực hiện các bước sau:

1. thay mỗi lần dùng tiên đề chọn và GCH bằng chứng minh của chúng từ $\mathbf{V} = \mathbf{L}$, từ đó được một chứng minh của $0 = 1$ trong $S$;
2. viết $\varphi^{\mathbf{L}}$ thay cho mỗi dòng $\varphi$ của chứng minh này, khi đó mỗi quy tắc của logic vẫn đúng (@thm:absm-relative-consistency);
3. đặt trước mỗi tiên đề đã tương đối hóa chứng minh của nó trong ZF (@thm:cstr-zf và @thm:cstr-minimal).

Dòng cuối là $(0 = 1)^{\mathbf{L}}$, tức là $0 = 1$. Vậy ta có một chứng minh của $0 = 1$ trong ZF. Không bước nào hỏi có một mô hình hay không, hoặc $\mathbf{V} = \mathbf{L}$ có đúng hay không.

::: corollary cor:gchl-no-refutation (Những gì không thể bác bỏ)
Nếu ZF phi mâu thuẫn thì ZF không chứng minh rằng tiên đề chọn sai, và ZFC không chứng minh rằng $2^{\aleph_0} \ne \aleph_1$.
:::

::: proof
Nếu ZF chứng minh phủ định của tiên đề chọn thì ZFC mâu thuẫn, và theo định lý, ZF cũng mâu thuẫn. Phát biểu thứ hai được chứng minh theo cùng cách.
:::

Đây là một nửa của tính độc lập của CH. Nửa kia nói rằng ZFC không chứng minh CH. Một mô hình trong không thể chỉ ra điều này theo cách mà $\mathbf{L}$ đã làm ở đây. Giả sử ZFC chứng minh rằng CH sai trong một mô hình trong do một công thức nào đó định nghĩa. Khi đó ZFC với $\mathbf{V} = \mathbf{L}$ cũng chứng minh như vậy. Nhưng với giả thiết $\mathbf{V} = \mathbf{L}$, mô hình trong duy nhất là chính $\mathbf{L}$ (@thm:cstr-minimal), và CH đúng trong $\mathbf{L}$. Cần có một ý tưởng mới, và ý tưởng đó là chủ đề của Chương 4 đến Chương 6.

::: remark rem:gchl-true
Có nên lấy $\mathbf{V} = \mathbf{L}$ làm một tiên đề mới không? Tiên đề này trả lời nhiều câu hỏi, và cho một bức tranh rõ ràng về mọi tập. Nhiều nhà lý thuyết tập hợp nói là không. Tiên đề nói rằng không có tập nào khác ngoài những tập mà các định nghĩa cho, và điều này giới hạn ý niệm về một tập con tùy ý. Phần tiếp theo và Chương 10 xét các bản số lớn, và ta sẽ thấy thêm một lý do nữa. Toán học không quyết định câu hỏi này bằng một chứng minh.
:::

## Các bản số lớn trong L

Một [[inaccessible-cardinal|bản số không đạt tới được]] là một bản số không đếm được, chính quy và giới hạn mạnh (@def:cum-inaccessible). Một bản số là không đạt tới được yếu nếu nó không đếm được, chính quy và là một bản số giới hạn. Trong $\mathbf{L}$, các bản số như vậy có còn giữ được tính chất của mình không?

::: proposition prop:gchl-inaccessible (Các bản số không đạt tới được đi xuống L)
Cho $\kappa$ là một bản số không đạt tới được yếu. Khi đó câu “$\kappa$ không đạt tới được” đúng trong $\mathbf{L}$, và $L_\kappa$ là một mô hình của ZFC và $\mathbf{V} = \mathbf{L}$.
:::

::: proof
*Chính quy.* Cho $\mu < \kappa$ và cho $f \in \mathbf{L}$ là một hàm từ $\mu$ vào $\kappa$. Khi đó $f$ cũng là một hàm trong $\mathbf{V}$, và $\kappa$ chính quy trong $\mathbf{V}$. Vậy các giá trị của $f$ bị chặn trong $\kappa$. Tính chất này tuyệt đối, nên $\kappa$ chính quy trong $\mathbf{L}$. Theo cùng cách đó, $\kappa$ là một bản số trong $\mathbf{L}$. Bản số này không đếm được trong $\mathbf{L}$, vì một hàm từ $\omega$ lên $\kappa$ trong $\mathbf{L}$ cũng sẽ là một hàm như vậy trong $\mathbf{V}$.

*Giới hạn.* Cho $\mu < \kappa$ là một bản số vô hạn của $\mathbf{L}$. Vì $\kappa$ là một bản số giới hạn trong $\mathbf{V}$, có một bản số $\nu$ của $\mathbf{V}$ với $\mu < \nu < \kappa$. Theo @ex:cstr-cardinals, $\nu$ là một bản số của $\mathbf{L}$. Vậy bản số kế tiếp của $\mu$ theo nghĩa của $\mathbf{L}$ không vượt quá $\nu$, nên nhỏ hơn $\kappa$.

*Giới hạn mạnh.* Trong $\mathbf{L}$ ta có GCH (@thm:gchl-gch). Vậy $\mathbf{L}$ nói rằng $2^\mu = \mu^+$, và ta vừa thấy bản số này nhỏ hơn $\kappa$. Vậy câu “$\kappa$ là một bản số giới hạn mạnh” đúng trong $\mathbf{L}$.

*Mô hình $L_\kappa$.* Theo @prop:cstr-l-kappa, $L_\kappa$ thỏa mọi tiên đề của ZF, có thể trừ tiên đề tập lũy thừa, và thỏa $\mathbf{V} = \mathbf{L}$. Ta làm việc trong $\mathbf{L}$ và cho $x \in L_\kappa$. Khi đó $x \subseteq L_\alpha$ với một bản số vô hạn $\alpha < \kappa$ nào đó của $\mathbf{L}$. Như trong @ex:gchl-powers, mỗi tập con của $L_\alpha$ thuộc $L_\gamma$ với $\gamma = (\alpha^+)^{\mathbf{L}} < \kappa$. Vậy $\{y \in L_\gamma : y \subseteq x\}$ là tập lũy thừa của $x$ trong $L_\kappa$, và nó là một phần tử của $L_{\gamma + 1} \subseteq L_\kappa$. Tiên đề chọn đúng trong $L_\kappa$ theo @thm:gchl-choice.
:::

Vậy $\mathbf{V} = \mathbf{L}$ không loại bỏ các bản số lớn cỡ nhỏ. Nếu ZFC với một bản số không đạt tới được phi mâu thuẫn thì ZFC với một bản số không đạt tới được và $\mathbf{V} = \mathbf{L}$ cũng vậy. Chương 10 chỉ ra rằng điều này kết thúc muộn nhất là ở các bản số đo được. Nếu có một bản số đo được thì $\mathbf{V} \ne \mathbf{L}$.

Ta có thể chứng minh rằng các bản số không đạt tới được tồn tại không? Nếu không, ta có thể chứng minh rằng chúng không gây hại gì không? Đây là hai câu hỏi khác nhau. Ta viết I cho câu “có một bản số không đạt tới được”, và viết $\operatorname{Con}(T)$ cho câu của số học nói rằng lý thuyết $T$ phi mâu thuẫn.

::: proposition prop:gchl-inaccessible-strength (Tồn tại và phi mâu thuẫn)
1. Nếu ZFC phi mâu thuẫn thì ZFC không chứng minh I.
2. Nếu ZFC với I phi mâu thuẫn thì ZFC không chứng minh câu $\operatorname{Con}(\mathrm{ZFC}) \to \operatorname{Con}(\mathrm{ZFC} + \mathrm{I})$.
:::

::: proof
Lý thuyết ZFC với I chứng minh $\operatorname{Con}(\mathrm{ZFC})$. Thật vậy, cho $\kappa$ là một bản số không đạt tới được. Khi đó $V_\kappa$ là một tập và là một mô hình của ZFC (@thm:cum-inaccessible-model), và một lý thuyết có mô hình thì phi mâu thuẫn. ZFC có thể thực hiện lập luận này, như @sec:cum-inaccessible giải thích. ZFC diễn giải số học bằng tập $\omega$ với tổng và tích trên đó. Vậy định lý bất toàn thứ hai cũng đúng cho ZFC và cho ZFC với I.

*Phần 1.* Nếu ZFC chứng minh I thì ZFC chứng minh $\operatorname{Con}(\mathrm{ZFC})$. Theo định lý bất toàn thứ hai của Gödel (@thm:inc-second), khi đó ZFC mâu thuẫn.

*Phần 2.* Giả sử ZFC chứng minh phép kéo theo này. ZFC với I chứng minh giả thiết của phép kéo theo, nên ZFC với I chứng minh $\operatorname{Con}(\mathrm{ZFC} + \mathrm{I})$. Đây là một lý thuyết chứng minh tính phi mâu thuẫn của chính mình. Theo định lý bất toàn thứ hai, lý thuyết đó mâu thuẫn.
:::

Ta so sánh phần 2 với @thm:gchl-consistency. Với AC, với GCH và với $\mathbf{V} = \mathbf{L}$, ta chứng minh được rằng chúng không thêm mâu thuẫn mới nào. Với I, không thể có một chứng minh như vậy, dù ta được dùng toàn bộ ZFC, trừ khi ZFC với I mâu thuẫn. Vậy lý thuyết ZFC với I mạnh hơn theo một nghĩa chặt chẽ. Người ta nói rằng lý thuyết này có *độ mạnh phi mâu thuẫn* cao hơn. Trong Mục 7.7, ta gặp một phát biểu về các cây có ít nhất là độ mạnh này, trong Chương 10 là các phát biểu về các siêu lọc, và trong Mục 11.8 là một phát biểu về các tập số thực.

::: check chk:gchl-consistency
1. Có người tìm được một mâu thuẫn trong ZFC với GCH. Điều này cho biết gì về ZF?
2. Vì sao chứng minh của @thm:gchl-consistency không cần một mô hình của ZF là một tập?
3. Cho $\kappa$ là một bản số không đạt tới được trong $\mathbf{L}$. Khi đó $\kappa$ có nhất thiết là một bản số trong $\mathbf{V}$ không?
4. Phần nào của chứng minh của @prop:gchl-inaccessible hỏng với một bản số kế tiếp như $\omega_1$?
:::
