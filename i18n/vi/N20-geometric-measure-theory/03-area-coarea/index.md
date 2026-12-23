---
title: "Công thức diện tích và công thức đối diện tích"
source: content/N20-geometric-measure-theory/03-area-coarea/index.md
source_hash: "d18b513a"
translator: agent
reviewed_by: ""
---

Một mặt cong có diện tích bằng bao nhiêu? Độ dài là giới hạn của độ dài các đường gấp khúc nội tiếp. Với diện tích, cách này không dùng được. @fig:arco-lantern cho thấy hai khối đa diện có mọi đỉnh nằm trên một mặt trụ. Với nhiều dải gồm các tam giác nhỏ, diện tích lớn quá mức, dù khối đa diện ở gần mặt trụ.

::: figure fig:arco-lantern {fig=n20-arco-lantern width=0.95}
Hai đèn lồng Schwarz trong mặt trụ có bán kính $1$ và chiều cao $1$, mỗi đèn lồng có $10$ đỉnh trên mỗi đường tròn. (a) Với $10$ dải, diện tích là $6.88$. (b) Với $30$ dải, diện tích là $10.98$. Diện tích của mặt trụ là $2\pi = 6.28$ (tất cả đã làm tròn).
:::

Lối ra là dùng đạo hàm. Tại hầu hết mọi điểm, một ánh xạ Lipschitz gần với một ánh xạ tuyến tính. Một ánh xạ tuyến tính nhân mọi diện tích với cùng một nhân tử, đó là Jacobi của nó. Tích phân của Jacobi là diện tích của ảnh, nếu bạn đếm mỗi điểm của ảnh đúng bằng số lần nó được đạt tới. Đây là *công thức diện tích*.

Nếu không gian đích có số chiều nhỏ hơn miền xác định, cùng nhân tử đó có một ý nghĩa khác. Nó so sánh thể tích trong miền xác định với diện tích của các tập mức. Đây là *công thức đối diện tích* (coarea). Nó chứa định lý Fubini và tọa độ cực. Nó cũng cho biết thể tích của một ống tăng với tốc độ bằng diện tích bề mặt của ống.

## Mục tiêu

Sau chương này bạn có thể:

- tính Jacobi của một ánh xạ tuyến tính từ định thức Gram và từ các định thức con của nó;
- tìm diện tích của các đường cong, đồ thị và mặt bằng công thức diện tích, kể cả với các ánh xạ đạt tới một điểm nhiều hơn một lần;
- chứng minh rằng các độ đo mặt của các cuốn sách trước là độ đo Hausdorff;
- chặn các lát cắt của một tập có số chiều bất kỳ bằng bất đẳng thức Eilenberg;
- lấy tích phân trên các tập mức bằng công thức đối diện tích;
- nói được với những $r$ nào thể tích của một ống có đạo hàm bằng diện tích của một tập mức;
- tìm diện tích của một vật thể lồi từ các bóng của nó;
- ước lượng diện tích của một tập mức từ các giá trị của một hàm trên một lưới.

## Kiến thức cần có

Từ N2: độ dài của một đường cong (@def:arc-length) và đèn lồng Schwarz (@prop:schwarz-lantern). Từ N6: ánh xạ tuyến tính và độ đo Lebesgue (@thm:cvar-linear), đổi biến (@thm:cvar-change-of-variables), tọa độ cực (@thm:cvar-polar, @prop:cvar-sphere-area) và độ đo Hausdorff của các ảnh (@prop:haus-lipschitz, @prop:haus-scaling, @thm:haus-jump). Cũng từ N6: định lý Tonelli (@thm:fub-tonelli, @thm:fub-complete), bổ đề Fatou (@thm:mct-fatou), hội tụ bị trội (@thm:mct-dominated), đạo hàm của tích phân (@thm:ldiff-lebesgue-differentiation, @thm:ldiff-ftc) và điểm gần nhất của một tập lồi (@thm:lsp-projection). Từ A2: công thức Cauchy-Binet (@cor:wedge-cauchy-binet) và căn bậc hai (@thm:spec-square-root). Từ G4: dạng thể tích (@eq:stk-volume-chart), phân hoạch đơn vị (@thm:pou-partition-exists) và các ống (@thm:vbd-tubular). Từ N11: miền Lipschitz (@ex:esb-domains, @eq:esb-surface).

Từ Chương 1: $\mathcal{H}^n$ là độ đo Lebesgue (@thm:hcov-lebesgue), và bất đẳng thức đẳng kính (@thm:hcov-isodiametric). Từ Chương 2: đạo hàm là một hàm Borel (@lem:lipf-borel), định lý Rademacher (@thm:lipf-rademacher), việc mở rộng (@thm:lipf-kirszbraun) và việc cắt thành các mảnh mà trên đó một ánh xạ gần như tuyến tính (@lem:lipf-linearization). Cũng từ Chương 2: hàm khoảng cách (@ex:lipf-distance), đạo hàm trên một tập mức (@exr:lipf-level) và, cho một bài tập, định lý Whitney (@thm:lipf-whitney).

Chữ $f$ chỉ một ánh xạ Lipschitz nếu không nói gì khác, còn $L$ là một ánh xạ tuyến tính hoặc một hằng số Lipschitz, như lời văn nói rõ. Chuẩn là chuẩn Euclid, và $|M|$ là chuẩn toán tử của một ma trận. Với $A \subset \mathbb{R}^n$, ta viết $|A|$ cho độ đo Lebesgue, và cho độ đo ngoài nếu $A$ không đo được. Độ đo $\mathcal{H}^s$ có hằng số của @def:hcov-hausdorff. Vậy $\mathcal{H}^n(A) = |A|$ trong $\mathbb{R}^n$, và $\mathcal{H}^0(A)$ là số điểm của $A$. Một tập là $\mathcal{H}^s$-đo được nếu nó đo được đối với độ đo ngoài $\mathcal{H}^s$. Các tập Borel và các tập có độ đo $0$ có tính chất này. Ta quy ước $0 \cdot \infty = 0$.
