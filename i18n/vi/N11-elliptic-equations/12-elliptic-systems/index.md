---
title: "Hệ eliptic và phản ví dụ của De Giorgi"
source: content/N11-elliptic-equations/12-elliptic-systems/index.md
source_hash: "a363e783"
translator: agent
reviewed_by: ""
---

Hãy kéo một dải cao su. Nó dài ra, và nó cũng mỏng đi. Lực kéo chỉ theo một hướng, nhưng các điểm của dải chuyển động theo hai hoặc ba hướng. Vậy độ dời là một hàm có nhiều thành phần, và một phương trình cho một thành phần chứa cả các thành phần khác.

Mỗi thành phần là nghiệm của một phương trình gần giống các phương trình của cuốn sách này. Các định lý của chúng ta còn đúng không?

::: figure fig:esy-opening {fig=n11-esy-opening width=0.95}
Một tấm dài $3$ và cao $1$, được giữ ở cạnh trái và bị kéo xuống ở cạnh phải. (a) Trước khi có tải. (b) Hình dạng sau khi có tải, tính bằng phần tử tuyến tính với $\lambda = \mu$ và vẽ với các độ dời được phóng to. Các đường nằm ngang trở thành đường cong, và tấm không chỉ dịch xuống mà còn dịch sang trái và sang phải.
:::

Các phương pháp năng lượng vẫn dùng được. Nghiệm yếu, bất đẳng thức Caccioppoli và các ước lượng Schauder chuyển được sang hệ, cùng với một câu hỏi mới: từ "eliptic" có nghĩa gì với một ma trận mà các phần tử là ma trận? Nguyên lý cực đại thì không còn. Định lý De Giorgi-Nash-Moser cũng mất theo. Năm 1968, chính De Giorgi tìm ra một hệ tuyến tính có hệ số bị chặn mà lại có một nghiệm không bị chặn.

Lý thuyết không dừng lại ở đó. Với một lớp lớn các hệ phi tuyến, nghiệm trơn ở ngoài một tập đóng nhỏ. Chương này chứng minh cả hai mặt: phản ví dụ, và định lý về tập nhỏ đó.

## Mục tiêu

Sau chương này bạn có thể:

- viết một hệ ở dạng yếu và quyết định xem nó có eliptic hay không, theo nghĩa mạnh hoặc theo nghĩa yếu;
- chứng minh rằng năng lượng của một hệ là cưỡng bức;
- giải các phương trình của một vật đàn hồi bị ngàm bằng bất đẳng thức Korn;
- nói những định lý chính quy nào đúng cho hệ, và vì sao;
- kiểm tra ví dụ của De Giorgi bằng tay và bằng máy tính;
- chứng minh rằng một nghiệm liên tục Hölder ở gần mỗi điểm mà tại đó năng lượng chuẩn hóa của nó nhỏ, và ước lượng độ lớn của tập còn lại.

## Kiến thức cần có

Từ Chương 3: nghiệm yếu và các phiếm hàm $f - \operatorname{div} F$ (@prop:ewk-dual), cùng với định lý Lax-Milgram (@thm:hilb-lax-milgram). Từ Chương 4: tỉ sai phân (@prop:edq-quotients) và chứng minh của bất đẳng thức Caccioppoli (@prop:edq-caccioppoli). Từ Chương 6: tích phân dao độ (@thm:esc-campanato), bổ đề lặp (@lem:esc-iteration) và chứng minh của @thm:esc-divergence. Từ Chương 7: bổ đề Gehring (@lem:ecz-gehring). Từ Chương 2: các phép nhúng (@thm:esm-embedding) và @cor:esm-sobolev-poincare. Ta so sánh với @thm:edg-holder, nhưng không dùng chứng minh của nó. Từ N8: định lý Plancherel (@thm:plch-plancherel). Từ N6: bổ đề phủ Vitali (@thm:ldiff-vitali-lemma) và độ đo Hausdorff (@def:haus-measure).

Trong chương này $n \ge 2$, và $N \ge 1$ là số các hàm chưa biết. Một chỉ số trên là chữ Hy Lạp thì không bao giờ là lũy thừa: $u^\alpha$ là thành phần thứ $\alpha$ của $u$. Với hai ma trận cùng kích thước, $\xi : \eta$ là tổng các tích của các phần tử tương ứng, và $|\xi|^2 = \xi : \xi$. Với $p \in \mathbb{R}^N$ và $q \in \mathbb{R}^n$, ma trận $p \otimes q$ có các phần tử $p^\alpha q_i$. Các hằng số $C$ có thể phụ thuộc vào $n$ và $N$ mà không cần nói rõ.
