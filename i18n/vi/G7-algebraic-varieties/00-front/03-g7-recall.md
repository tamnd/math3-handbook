---
title: "Những gì G7 nhắc lại từ A7 và các cuốn sách trước"
source: content/G7-algebraic-varieties/00-front/03-g7-recall.md
source_hash: "cc23c2c8"
translator: agent
reviewed_by: ""
---

Cuốn sách này không chứng minh lại những gì đã được chứng minh trong A7, G1 và các cuốn sách khác mà nó dựa vào, trực tiếp hay gián tiếp. Trang này liệt kê những gì nó nhắc lại, mỗi nhóm ý tưởng một đoạn ngắn, theo thứ tự các chương dùng chúng lần đầu. Mỗi đoạn nêu các nhãn của những cuốn sách trước, nên bạn có thể mở chính định nghĩa hay định lý đó. Các đa tạp trở lại trong nhiều chương nằm ở @sec:g7-how-to-use.

## Dùng từ Chương 1 trở đi

**Không điểm và iđêan.** A4 đã định nghĩa tập không điểm $V(S)$ của một tập $S$ các đa thức, các đa tạp afin và iđêan $I(X)$ của một tập điểm (@def:noeth-variety). Hợp hữu hạn và giao của các đa tạp afin là đa tạp afin (@prop:noeth-variety-operations). Vành đa thức trên một trường là vành Noether (@cor:noeth-polynomials). Vì vậy hữu hạn phương trình luôn là đủ, và một xích giảm các đa tạp afin phải dừng (@prop:noeth-varieties-stop).

**Định lý không điểm (Nullstellensatz).** Cho $k$ đóng đại số. Nếu một đa thức $f$ triệt tiêu tại mọi không điểm chung của một iđêan $J$, thì một lũy thừa của $f$ nằm trong $J$ (@thm:nlst-strong). Vì vậy các đa tạp afin ứng với các iđêan căn, các đa tạp bất khả quy ứng với các iđêan nguyên tố, và các điểm ứng với các iđêan tối đại (@prop:nlst-varieties). Vành tọa độ của $X$ là $k[x_1, \dots, x_n]/I(X)$ (@def:nlst-coordinate-ring). Mọi chương dùng cuốn từ điển này.

**Không gian bất khả quy.** Một không gian là bất khả quy khi nó khác rỗng và không là hợp của hai tập con đóng nhỏ hơn (@def:prsp-irreducible). Một không gian Noether là hợp của hữu hạn thành phần bất khả quy (@thm:prsp-components). A7 đã áp dụng điều này cho phổ nguyên tố của một vành Noether (@def:prsp-spectrum), và Chương 1 dùng nó cho các tập điểm trong $k^n$.

**Phân tích duy nhất và iđêan.** Vành đa thức trên một trường với số biến bất kỳ là một miền phân tích duy nhất (@cor:pring-z-ufd), và bổ đề Gauss liên hệ các nhân tử trên một vành với các nhân tử trên trường các thương của nó (@thm:pring-gauss-lemma, @lem:pring-divides-primitive). Với các iđêan đôi một nguyên tố cùng nhau, định lý phần dư Trung Hoa viết một vành thương thành một tích (@thm:rcrt-crt). Các Chương 1 và 7 dùng các nhân tử cho đường cong phẳng, và các Chương 8 và 12 dùng tích các vành.

**Địa phương hóa.** Vành $A_f$ chứa các phân thức $a/f^n$ (@def:lclz-away), và $A_{\mathfrak{p}}$ chứa các phân thức $a/s$ với $s \notin \mathfrak{p}$ (@def:lclz-at-prime). Một ánh xạ từ $A$ biến các mẫu số thành các phần tử khả nghịch thì mở rộng được theo đúng một cách lên các phân thức (@thm:lclz-universal). Chương 1 đọc $A_f$ như các hàm trên tập mở nơi $f \neq 0$, và Chương 3 đọc $A_{\mathfrak{p}}$ như các hàm gần một điểm. Để kiểm tra một môđun bằng $0$ hay một dãy là khớp, chỉ cần xét các iđêan tối đại (@prop:lclz-exact-local).

**Tích tensor của các đại số.** Các tensor $e_i \otimes f_j$ của hai cơ sở tạo thành một cơ sở của tích tensor (@thm:tnsm-free), và tích tensor của hai đại số là một đại số (@thm:tnsm-algebra). Chương 1 dùng vành này cho tích của hai đa tạp.

**Kết thức.** Kết thức của hai đa thức một biến bằng $0$ đúng khi chúng có một nghiệm chung trong một trường lớn hơn (@def:splf-resultant). Các Chương 1, 3 và 7 dùng nó để khử một ẩn từ hai phương trình.

## Dùng từ Chương 2 trở đi

**Dạng toàn phương.** Khi $2 \neq 0$ trong trường, một dạng toàn phương cũng chính là một dạng song tuyến tính đối xứng (@thm:form-polarization), và trong một cơ sở thích hợp nó là một tổng các bội của các bình phương (@thm:form-orthogonal-basis). Chương 2 dùng điều này để phân loại các mặt bậc hai của không gian xạ ảnh.

## Dùng từ Chương 3 trở đi

**Định lý Lüroth.** Mỗi trường nằm giữa $K$ và $K(t)$ và lớn hơn $K$ là $K(u)$ với một phần tử $u$ (@thm:aclo-luroth). Chương 3 đọc nó như một khẳng định về các đường cong cho bởi một tham số.

## Dùng từ Chương 4 trở đi

**Mở rộng nguyên.** Các phần tử nguyên tạo thành một vành, và một mở rộng nguyên của một mở rộng nguyên là nguyên (@prop:intx-tower). Tính nằm trên nói rằng mỗi iđêan nguyên tố $\mathfrak{p}$ của $A$ là $\mathfrak{q} \cap A$ với một iđêan nguyên tố $\mathfrak{q}$ của một mở rộng nguyên $B$ (@thm:intx-lying-over), và $A$ và $B$ có cùng số chiều (@cor:intx-dimension). Chương 4 đọc điều này như hình học của các cấu xạ hữu hạn.

**Số chiều.** Trên một trường vô hạn, chuẩn hóa Noether làm cho một đại số afin khác không là hữu hạn trên một vành đa thức (@thm:nlst-noether-normalization). Chiều Krull của một miền afin là bậc siêu việt của trường các thương của nó (@thm:nlst-dimension), và bậc này không phụ thuộc vào cơ sở siêu việt (@thm:aclo-degree-invariant). Trong một miền afin, độ cao của một iđêan nguyên tố và số chiều của vành thương của nó cộng lại bằng số chiều của vành (@prop:nlst-catenary). Theo định lý Krull, trong một vành Noether một iđêan nguyên tố tối tiểu trên $n$ phần tử có độ cao nhiều nhất là $n$ (@thm:kpit-height).

**Mở rộng tách được.** Mọi trường có đặc số 0 và mọi trường hữu hạn đều hoàn chỉnh (@thm:sepn-perfect-fields), và một trường đóng đại số cũng hoàn chỉnh. Một mở rộng tách được hữu hạn có một phần tử nguyên thủy (@thm:sepn-primitive-element). Chương 4 dùng nó để tìm một siêu mặt song hữu tỉ với một đa tạp cho trước, và Chương 8 dùng nó cho các đường cong. Một phần tử tách được trên một mở rộng tách được hữu hạn của $K$ thì tách được trên $K$ (@cor:sepn-separable-tower), điều mà các Chương 4 và 12 dùng.

**Bổ đề Nakayama.** Cho $M$ là một môđun hữu hạn sinh trên một vành địa phương với iđêan tối đại $\mathfrak{m}$. Nếu $\mathfrak{m}M = M$ thì $M = 0$ (@thm:jrad-nakayama). Các Chương 4 đến 8 và Chương 12 dùng nó.

## Dùng từ Chương 5 trở đi

**Vành địa phương chính quy.** Chiều nhúng của một vành địa phương Noether là $\dim_k \mathfrak{m}/\mathfrak{m}^2$ (@def:rlr-edim), và nó ít nhất bằng số chiều của vành (@prop:rlr-dim-edim). Vành là chính quy khi hai số này bằng nhau (@def:rlr-regular-local). Khi đó nó là một miền nguyên (@thm:rlr-domain), và $\mathfrak{m}$ có một hệ tham số chính quy (@def:rlr-regular-parameters). Vành thương theo một phần tử $f \neq 0$ của $\mathfrak{m}$ vẫn chính quy đúng khi $f \notin \mathfrak{m}^2$ (@cor:rlr-hypersurface). Chương 5 chứng minh rằng đây là các vành địa phương tại các điểm trơn. Chương này cũng dùng việc giao của mọi lũy thừa của $\mathfrak{m}$ bằng $0$ (@thm:acmp-krull-intersection).

## Dùng từ Chương 6 trở đi

**Vành định giá rời rạc.** Một vành địa phương Noether có số chiều 1 là chính quy đúng khi nó là một vành định giá rời rạc (@prop:rlr-dimension-one). Iđêan tối đại của nó có một phần tử sinh $\pi$, gọi là phần tử đơn trị hóa (@def:dede-uniformizer), và mỗi phần tử khác không là $u\pi^n$ với $u$ khả nghịch (@lem:dede-powers). Chương 6 dùng nó để đo cấp của các không điểm và cực điểm trên một đường cong, và Chương 8 dựng các ước từ những cấp này.

**Chuỗi lũy thừa.** Đầy đủ hóa của một vành đa thức tại gốc là vành các chuỗi lũy thừa hình thức (@prop:acmp-power-series). Bổ đề Hensel nâng một nghiệm đơn từ trường thặng dư lên một vành địa phương đầy đủ (@prop:acmp-hensel). Chương 6 dùng cả hai để đưa một điểm kép của một đường cong về một dạng đơn giản.

## Dùng từ Chương 7 trở đi

**Độ dài và vành Artin.** Độ dài của một môđun là độ dài của một chuỗi hợp thành (@def:flen-length), và nó cộng tính trên các dãy khớp ngắn (@thm:flen-length-additive). Một đại số hữu hạn chiều trên một trường là vành Artin (@prop:nart-finite-algebra), và một vành Artin là tích của các vành Artin địa phương (@thm:nart-structure). Chương 7 đo giao của hai đường cong tại một điểm bằng một số chiều như vậy.

**Đa thức Hilbert.** Với một môđun phân bậc hữu hạn sinh trên một vành đa thức, số chiều của các phần có bậc lớn là các giá trị của một đa thức (@thm:hsam-hilbert). Chương 7 đọc bậc của một đa tạp xạ ảnh từ đa thức này.

## Dùng từ Chương 8 trở đi

**Miền Dedekind.** Một miền Noether là miền Dedekind đúng khi địa phương hóa của nó tại mỗi iđêan nguyên tố khác không là một vành định giá rời rạc (@prop:dede-local). Mỗi iđêan khác không là tích các iđêan nguyên tố theo đúng một cách (@thm:dede-factorization). Trong một mở rộng tách được hữu hạn của trường các thương, bao đóng nguyên lại là một miền Dedekind (@prop:dede-closure). Một môđun hữu hạn sinh không xoắn trên một miền iđêan chính là tự do (@cor:snf-torsion-free). Chương 8 dùng các sự kiện này cho các hàm trên một đường cong trơn.

**Bao đóng nguyên.** Bao đóng nguyên của một miền nguyên trong trường các thương của nó giao hoán với địa phương hóa (@prop:intx-normal-local). Bao đóng nguyên của một miền Noether đóng nguyên trong một mở rộng tách được hữu hạn của trường các thương của nó là một môđun hữu hạn (@thm:intx-finite-closure). Một miền phân tích duy nhất là đóng nguyên (@prop:intx-ufd-normal). Một miền nguyên Noether địa phương có số chiều 1 là đóng nguyên đúng khi nó là một vành định giá rời rạc (@thm:dede-dvr). Chương 8 dùng bao đóng nguyên để dựng mô hình trơn của một đường cong, Chương 9 so sánh nó với phép nổ các điểm kỳ dị, và Chương 12 biến nó thành một đa tạp.

## Dùng từ Chương 10 trở đi

**Lũy thừa ngoài và tọa độ Plücker.** Một không gian con có số chiều $r$ cho một $r$-vectơ khả phân, sai khác một thừa số khác không (@prop:wedge-subspace). Các tọa độ của nó là các tọa độ Plücker (@def:wedge-decomposable), và với $r = 2$ các hệ thức Plücker xác định những 2-vectơ nào khả phân (@thm:wedge-decomposable). Chương 10 dựng đa tạp Grassmann từ chúng và dùng nó để tìm các đường thẳng trên các mặt, và Chương 11 bắt đầu từ những đường thẳng này.
