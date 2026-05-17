(define (domain blocksworld)
  (:requirements :strips :action-costs)

  (:predicates
    (observed_obs1)
    (observed_obs2)
    (on ?x ?y)
    (ontable ?x)
    (clear ?x)
    (holding ?x)
    (handempty)
  )

  

(:functions
    (total-cost)
)

(:action pickup
    :parameters (?x)
    :precondition (and (clear ?x) (ontable ?x) (handempty))
    :effect (and
      (holding ?x)
      (not (clear ?x))
      (not (ontable ?x))
      (not (handempty))
        (increase (total-cost) 1)
    )
  )

  (:action putdown
    :parameters (?x)
    :precondition (holding ?x)
    :effect (and
      (ontable ?x)
      (clear ?x)
      (handempty)
      (not (holding ?x))
        (increase (total-cost) 1)
    )
  )

  (:action stack
    :parameters (?x ?y)
    :precondition (and (holding ?x) (clear ?y))
    :effect (and
      (on ?x ?y)
      (clear ?x)
      (handempty)
      (not (holding ?x))
      (not (clear ?y))
        (increase (total-cost) 1)
    )
  )

  (:action unstack
    :parameters (?x ?y)
    :precondition (and (on ?x ?y) (clear ?x) (handempty))
    :effect (and
      (holding ?x)
      (clear ?y)
      (not (on ?x ?y))
      (not (clear ?x))
      (not (handempty))
        (increase (total-cost) 1)
    )
  )
)