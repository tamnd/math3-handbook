---
title: Tóm tắt
source: content/A6-modules/12-jacobson-radical/summary.md
source_hash: "eedecf1c"
translator: agent
reviewed_by: ""
---

- Căn Jacobson $J(R)$ là giao của các iđêan trái tối đại (@def:jrad-jacobson-radical). Nó là tập các $x$ linh hóa mọi môđun đơn, hay tập các phần tử sao cho $1 - rx$ khả nghịch với mỗi $r$, và nó là một iđêan hai phía, không đổi khi dùng bên phải (@thm:jrad-characterizations). Chẳng hạn $J(\mathbb{Z}/72) = (6)$ và $J(\mathbb{Z}) = 0$.
- Nếu $x$ lũy linh thì $1 - x$ khả nghịch, và $u$ khả nghịch đúng khi ảnh của nó trong $R/J(R)$ khả nghịch (@prop:jrad-unit-criterion). $J(R/J(R)) = 0$ (@prop:jrad-quotient).
- Một iđêan nil nằm trong $J(R)$ (@def:jrad-nil-ideal, @prop:jrad-nil-in-radical). $J(T_n(k))$ là tập các ma trận tam giác trên ngặt (@prop:jrad-triangular), và $J(k[C_n]) = (t^m - 1)$ với $n = qm$, trong đó $q$ là một lũy thừa của $p = \operatorname{char} k$ và $p \nmid m$ (@prop:jrad-group-algebra).
- Bổ đề Nakayama: một môđun hữu hạn sinh $M$ với $J(R)M = M$ thì bằng $0$ (@thm:jrad-nakayama). Các phần tử sinh của $M/J(R)M$ nâng lên thành các phần tử sinh của $M$ (@cor:jrad-lift-generators). Trên một vành địa phương, các tập sinh tối tiểu là các phép nâng của các cơ sở của $M/\mathfrak{m}M$ (@prop:jrad-minimal-generators), và các môđun xạ ảnh hữu hạn sinh là tự do (@prop:jrad-local-free).
- Với một vành Artin trái, $J(R)$ lũy linh (@thm:jrad-artinian-nilpotent) và $R/J(R)$ nửa đơn (@thm:jrad-semisimple-quotient). Với một đại số hữu hạn chiều, $x \in J(A)$ đúng khi mỗi $ax$ lũy linh, và trong đặc số $0$ phép kiểm tra vết tìm ra $J(A)$ (@prop:jrad-finite-dimensional, @alg:jrad-radical).
- Một tổng các môđun đơn là Artin hoặc Noether đúng khi nó là tổng hữu hạn (@lem:jrad-semisimple-chains). Vậy trên một vành Artin trái, một môđun là Artin đúng khi nó là Noether, và khi đó nó có độ dài hữu hạn. Nói riêng vành là vành Noether trái (@thm:jrad-hopkins-levitzki).
- Các lũy đẳng nâng được modulo một iđêan nil bằng bước $a \mapsto 3a^2 - 2a^3$ (@thm:jrad-lifting-idempotents, @alg:jrad-lift), và các hệ đầy đủ các lũy đẳng trực giao cũng vậy (@prop:jrad-lift-orthogonal). Với một vành Artin trái, $P \mapsto P/J(R)P$ cho một tương ứng một đối một giữa các môđun không phân tích được chính và các môđun đơn (@def:jrad-principal-indecomposable, @prop:jrad-pim-simple).
