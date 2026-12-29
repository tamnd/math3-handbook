---
title: "Có bao nhiêu cách bằng nhau"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/01-ntyp-opening.md
source_hash: "63d5c656"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp, hai phần tử bằng nhau hoặc không bằng nhau, và chỉ có thế. Trong lý thuyết kiểu, phát biểu $x = y$ là một kiểu, và kiểu này có thể có nhiều phần tử. Hai đường $p, q : x = y$ cho một kiểu mới $p = q$, và hai phần tử của kiểu này cho một kiểu thứ ba. Quá trình này tiếp diễn không dừng. Vậy ta có thể hỏi một kiểu $A$ có bao nhiêu đường giữa hai phần tử. Ta có thể hỏi điều tương tự về các đường giữa hai đường như thế, và có thể hỏi điều này còn tiếp tục lên cao tới đâu.

Ta đếm “sai khác các đường”. Chẳng hạn, một kiểu có một phần tử, sai khác các đường, khi nó co rút được, và không có phần tử nào khi nó có một ánh xạ tới $\mathbf{0}$. Ta hãy đếm với năm kiểu.

1. Kiểu một phần tử $\mathbf{1}$ co rút được (@sec:eqvt-contractible). Giữa hai phần tử có một đường, và giữa hai đường lại có một đường, vì các kiểu đường của một kiểu co rút được đều co rút được.
2. Kiểu $\mathbf{2}$ có hai phần tử. Nhờ tương đương $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ của @sec:uafe-known, @thm:eqvt-ap-equivalence và @thm:pths-coproduct, kiểu $0_{\mathbf{2}} = 0_{\mathbf{2}}$ tương đương với $\mathbf{1}$, còn $0_{\mathbf{2}} = 1_{\mathbf{2}}$ tương đương với $\mathbf{0}$. Vậy có một đường từ một phần tử tới chính nó và không có đường nào tới phần tử kia. Giữa hai đường song song có một đường.
3. Kiểu $\mathbb{N}$ có tính chất như $\mathbf{2}$, nhưng có vô hạn phần tử. Theo @prop:pths-nat-codes, kiểu $m = n$ tương đương với $\mathrm{code}(m, n)$, và kiểu này là $\mathbf{1}$ hoặc $\mathbf{0}$.
4. Vũ trụ $\mathcal{U}_0$ tại điểm $\mathbf{2}$ thì khác. Theo @ex:uafe-two-matchings, kiểu $\mathbf{2} = \mathbf{2}$ tương đương với $\mathbf{2}$, nên nó có hai phần tử $\mathrm{refl}_{\mathbf{2}}$ và $\mathrm{ua}(\mathrm{exch})$. Giữa hai vòng trong số này có một đường hoặc không có đường nào, như giữa hai phần tử của $\mathbf{2}$. Lên thêm một độ cao nữa, giữa hai đường song song nối các vòng, có một đường.
5. Một vòng quanh một lỗ là đường tròn $S^1$ của Chương 6, với một điểm $\mathrm{base}$ và một vòng tại điểm đó. Chương 8 chứng minh rằng các vòng tại $\mathrm{base}$ tương ứng với các số nguyên. Vậy có vô hạn vòng, và giữa hai vòng có một đường hoặc không có đường nào. Cho tới Chương 8, ta chỉ dùng ví dụ này như một hình ảnh minh họa.

Bảng sau tập hợp các số đếm. Cột “Đường” đếm các đường từ một điểm tới một điểm. Cột “2-đường” đếm các đường giữa hai đường song song.

| Kiểu | Điểm | Đường | 2-đường | Bậc |
| --- | --- | --- | --- | --- |
| $\mathbf{1}$ | một | một | một | $-2$ |
| $\mathbf{2}$ | hai | một hoặc không | một | $0$ |
| $\mathbb{N}$ | vô hạn | một hoặc không | một | $0$ |
| $\mathcal{U}_0$ tại $\mathbf{2}$ | chỉ xét một kiểu | hai vòng | một hoặc không | không phải $0$ hay thấp hơn |
| $S^1$ tại $\mathrm{base}$ | chỉ xét một điểm | mỗi số nguyên một vòng | một hoặc không | $1$ (Chương 8) |

@fig:ntyp-table vẽ một số điểm và vòng của các kiểu này. Trong mỗi dòng của bảng có một cột đầu tiên mà từ đó mọi ô đều là “một”. Bậc của kiểu bằng số thứ tự của cột này trừ đi hai, trong đó cột “Điểm” có số thứ tự $0$. Vậy $\mathbf{1}$ có bậc $-2$, còn $\mathbf{2}$ và $\mathbb{N}$ có bậc $0$. Với đường tròn, cột đầu tiên như thế là cột kế tiếp, không có trong bảng, nên đường tròn có bậc $1$. Với $\mathcal{U}_0$, dòng này chỉ nói điều xảy ra tại điểm $\mathbf{2}$. Các kiểu khác trong $\mathcal{U}_0$ có thể có nhiều vòng hơn, nên cột cuối cho $\mathcal{U}_0$ chỉ là một chặn dưới. @sec:ntyp-loops chứng minh rằng $\mathcal{U}_0$ không phải là một tập hợp, và phần ghi chú cho biết những gì đã biết ở phía trên bậc đó.

::: figure fig:ntyp-table {fig=f11-ntyp-table width=0.85}
Các điểm và các vòng của năm kiểu, mỗi dòng một kiểu. Cột giữa vẽ những điểm mà không đường nào nối với nhau: mọi điểm của $\mathbf{1}$ và $\mathbf{2}$, bốn điểm của $\mathbb{N}$, và ba kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$ trong $\mathcal{U}_0$. Cột bên phải vẽ một điểm cùng các vòng của nó khác $\mathrm{refl}$. Ba kiểu đầu không có vòng nào như thế. Vũ trụ có vòng $\mathrm{ua}(\mathrm{exch})$ tại $\mathbf{2}$, còn đường tròn có $\mathrm{loop}$ và nghịch đảo của nó tại $\mathrm{base}$.
:::

Cần nói đôi lời về việc các bậc bắt đầu từ số âm. Định nghĩa trong @sec:ntyp-hierarchy dùng đệ quy theo độ cao: một kiểu có bậc $n + 1$ khi mọi kiểu đường của nó có bậc $n$. Khi đó bậc dưới cùng, gồm các kiểu co rút được, nhận số $-2$. Các mệnh đề nhận $-1$ và các tập hợp nhận $0$. Cách đánh số này đến từ lý thuyết đồng luân, trong đó một không gian bậc $n$ là một $n$-kiểu và không có nhóm đồng luân nào ở trên chiều $n$. F7 đếm cũng các bậc này nhưng bắt đầu từ $0$, và @sec:ntyp-hierarchy cho cách đổi.

Thứ tự của chương như sau. @sec:ntyp-propositions và @sec:ntyp-subtypes nghiên cứu các mệnh đề và các tập hợp, cùng các ánh xạ và các kiểu con đi kèm. @sec:ntyp-hedberg chứng minh rằng các kiểu có đẳng thức quyết định được là các tập hợp. @sec:ntyp-hierarchy định nghĩa các bậc một cách tổng quát và chứng minh các quy tắc đóng. @sec:ntyp-universe nghiên cứu kiểu của mọi kiểu ở một bậc và các ánh xạ có các thớ ở một bậc. @sec:ntyp-loops đọc ra bậc từ các không gian vòng, và @sec:ntyp-logic chuyển sang logic.

::: check chk:ntyp-opening

1. Vì sao số vòng tại $\mathbf{2}$ trong $\mathcal{U}_0$ không cho ta số vòng tại $\mathbf{2} \times \mathbf{2}$?
2. Trong dòng của $\mathbf{2}$, vì sao ô về các đường là “một hoặc không” chứ không phải là “một”?
3. Hãy đếm các đường từ $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ và các đường giữa hai đường như thế.
:::
